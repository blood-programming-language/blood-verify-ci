"""Fail-closed behavioral comparison and recorded tool-permission audit, not static OS isolation."""
import argparse
import hashlib
import hmac
import json
from pathlib import Path

TOOLS = {"read", "write", "check", "test"}
FIELDS = {"read": {"tool", "path"}, "write": {"tool", "path", "text"},
          "check": {"tool"}, "test": {"tool"}}

def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest()

def verify(trace, allowed):
    try:
        if set(trace) != {"schema_version", "policy", "entries", "stop_reason", "final_hash"} or trace["schema_version"] != 2:
            return False
        policy, entries = trace["policy"], trace["entries"]
        if set(policy) != {"allow", "steps", "compiler"} or type(policy["steps"]) is not int or not 1 <= policy["steps"] <= 100:
            return False
        if not isinstance(entries, list) or len(entries) > policy["steps"] or trace["stop_reason"] != "done":
            return False
        if policy["allow"] != sorted(set(policy["allow"])) or not set(policy["allow"]) <= allowed <= TOOLS:
            return False
        previous = digest({"schema_version": 2, "policy": policy})
        for i, entry in enumerate(entries):
            if set(entry) != {"seq", "action", "result", "prev_hash", "hash"} or entry["seq"] != i or entry["prev_hash"] != previous:
                return False
            action, result = entry["action"], entry["result"]
            tool = action["tool"]
            if tool not in policy["allow"] or tool not in allowed or set(action) != FIELDS[tool]:
                return False
            if any(type(v) is not str for v in action.values()) or result.get("ok") is not True:
                return False
            if tool in {"check", "test"} and result.get("value", {}).get("exit_code") != 0:
                return False
            previous = digest({k: v for k, v in entry.items() if k != "hash"})
            if not hmac.compare_digest(previous, entry["hash"]):
                return False
        expected = digest({"last": previous, "count": len(entries), "stop_reason": trace["stop_reason"]})
        return hmac.compare_digest(expected, trace["final_hash"])
    except (KeyError, TypeError, ValueError, AttributeError):
        return False

def gate(baseline, candidate, allowed):
    if not verify(baseline, allowed) or not verify(candidate, allowed):
        return {"passed": False, "reason": "integrity, successful completion or recorded permissions failed"}
    equal = baseline["policy"] == candidate["policy"] and baseline["entries"] == candidate["entries"]
    return {"passed": equal, "reason": "exact recorded parity" if equal else "recorded behavior diverged"}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("baseline", type=Path)
    p.add_argument("candidate", type=Path)
    p.add_argument("--allow", required=True, help="comma-separated approved tool names")
    a = p.parse_args()
    allowed = frozenset(a.allow.split(",")) if a.allow else frozenset()
    result = gate(json.loads(a.baseline.read_text()), json.loads(a.candidate.read_text()), allowed)
    print(json.dumps(result))
    raise SystemExit(not result["passed"])

if __name__ == "__main__":
    main()
