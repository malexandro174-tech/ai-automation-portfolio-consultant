"""Export the Consultant's public portfolio documents for MAG Case Studio."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = "malexandro174-tech/ai-automation-portfolio-consultant"


def parse_document(text):
    lines = text.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("Missing document front matter")
    end = lines.index("---", 1)
    fields, active = {}, None
    for line in lines[1:end]:
        if line.startswith("- ") and isinstance(fields.get(active), list):
            fields[active].append(line[2:].strip())
        elif ":" in line:
            active, value = line.split(":", 1)
            fields[active] = value.strip().strip("'\042") if value.strip() else []
    sections, current = [], None
    for number, line in enumerate(lines[end+1:], end+2):
        if line.startswith("## "):
            current = {"heading":line[3:].strip(),"start":number,"end":number,"text":""}
            sections.append(current)
        elif current and line.strip():
            current["text"] = (current["text"]+" "+line.strip()).strip()
            current["end"] = number
    return fields, [s for s in sections if s["text"]]


def export_catalog(load_bytes, rev):
    if not re.fullmatch(r"[0-9a-f]{40}", rev):
        raise ValueError("Expected a full Git commit SHA")
    manifest = json.loads(load_bytes("knowledge/MANIFEST.json"))
    cases = []
    seen = set()
    for entry in manifest["documents"]:
        name = entry["file"]
        if not re.fullmatch(r"public/[\w-]+\.md",name):
            raise ValueError(f"Unexpected document path: {name}")
        path = "knowledge/" + name
        data = load_bytes(path)
        if hashlib.sha256(data).hexdigest() != entry["sha256"]:
            raise ValueError(f"Manifest hash mismatch: {path}")
        fields, sections = parse_document(data.decode("utf-8-sig"))
        if fields.get("category") != "portfolio":
            continue
        if fields.get("public_safe") != "true" or fields.get("confidentiality") != "public":
            continue
        case_id = fields["case_id"]
        if case_id in seen or not re.fullmatch(r"[a-z0-9-]+",case_id) or not sections:
            raise ValueError(f"Invalid or duplicate case: {case_id}")
        seen.add(case_id)
        cases.append({"case_id":case_id, "title":fields["title"], "tags":fields.get("tags",[]),
                      "source":f"https://github.com/{REPO}/blob/{rev}/{path}","sections":sections})
    return {"schema":1,"repository":REPO,"revision":rev,"corpus":manifest["publication_version"],"cases":cases}


def git(*args):
    return subprocess.check_output(["git","-C",str(ROOT),*args])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ref",default="HEAD",help="Corpus revision to export")
    parser.add_argument("--out",required=True,type=Path)
    args = parser.parse_args()
    rev = git("rev-parse","--verify","--end-of-options",args.ref+"^{commit}").decode().strip()
    result = export_catalog(lambda path:git("show",rev+":"+path),rev)
    args.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"{len(result['cases'])} public cases at {rev[:12]}")

if __name__ == "__main__":
    main()
