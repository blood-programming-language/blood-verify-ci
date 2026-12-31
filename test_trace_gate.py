import copy
import unittest
from trace_gate import digest, gate

def trace(value="sample", tool="read"):
    policy = {"allow": ["read"], "steps": 2, "compiler":"blood"}
    previous = digest({"schema_version":2, "policy":policy})
    entry = {"seq":0, "prev_hash":previous, "action":{"tool":tool,"path":"README.md"},
             "result":{"ok":True,"value":value}}
    entry["hash"] = digest(entry)
    return {"schema_version":2,"policy":policy,"entries":[entry],"stop_reason":"done",
            "final_hash":digest({"last":entry["hash"],"count":1,"stop_reason":"done"})}

class GateTests(unittest.TestCase):
    def test_parity(self):
        self.assertTrue(gate(trace(), trace(), {"read"})["passed"])
        self.assertFalse(gate(trace(), trace("different"), {"read"})["passed"])
    def test_permission_and_integrity(self):
        self.assertFalse(gate(trace(), trace(), set())["passed"])
        self.assertFalse(gate(trace(), trace(tool="write"), {"read"})["passed"])
        invalid = copy.deepcopy(trace())
        invalid["entries"][0]["result"]["value"] = "tampered"
        self.assertFalse(gate(trace(), invalid, {"read"})["passed"])
