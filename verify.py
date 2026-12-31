"""Local evidence gate, not a search-engine score. Reject dangling local links and missing source."""
import argparse,json,re
from pathlib import Path

NEEDED=("README.md","LICENSE","SECURITY.md","CONTRIBUTING.md","AGENTS.md","llms.txt","llms-full.txt")
EXT={".blood",".py",".js",".sh",".html",".yml"}
def audit(root):
    p=Path(root).resolve(); checks={}
    checks["trust_files"]=all((p/x).is_file() for x in NEEDED)
    checks["skill"]=any(p.glob("skills/*/SKILL.md"))
    checks["workflow"]=any(p.glob(".github/workflows/*.yml"))
    checks["source"]=any(x.is_file() and x.suffix in EXT and not any(part.startswith(".") for part in x.relative_to(p).parts) for x in p.rglob("*"))
    bad=[]
    for file in p.rglob("*"):
        if file.suffix not in {".md",".txt"} or not file.is_file() or file.stat().st_size>500000:continue
        if any(part in {"node_modules","vendor",".git"} for part in file.relative_to(p).parts):continue
        source=re.sub(r"```.*?```","",file.read_text(encoding="utf-8",errors="replace"),flags=re.S)
        for link in re.findall(r"\]\(([^)]+)\)",source):
            if "://" in link or link.startswith(("#","mailto:")):continue
            target=(file.parent/link.split("#")[0]).resolve()
            if not target.is_relative_to(p) or not target.exists():bad.append({"file":str(file.relative_to(p)),"target":link})
    checks["local_links"]=not bad
    return {"checks":checks,"broken_links":bad,"passed":all(checks.values())}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("repo");args=p.parse_args()
    report=audit(args.repo);print(json.dumps(report,indent=2));raise SystemExit(not report["passed"])
if __name__=="__main__":main()
