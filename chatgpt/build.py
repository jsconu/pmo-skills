"""Build a reproducible ChatGPT preview with Python 3.10+."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
NAME = "ondatrace-pmo-skills"
DESCRIPTION = "Use 25 project management methods to turn project notes into charters, meeting actions, status updates, budget checks, risk reviews, decisions and portfolio briefs."


def build(out):
    body = (HERE / "instructions.md").read_text(encoding="utf-8")
    files = {"LICENSE": (ROOT / "LICENSE").read_bytes()}
    base = ROOT / "plugins/ondatrace-pmo-skills/skills"
    count = 0
    for source in sorted(base.glob("*/*/SKILL.md")):
        name = source.parent.name
        if name == "ask-justin" or source.parent.parent.name == "deprecated":
            continue
        _, metadata, method = source.read_text(encoding="utf-8").split("---", 2)
        description = next(line[13:] for line in metadata.splitlines() if line.startswith("description: "))
        path = f"references/{name}/method.md"
        if path in files:
            raise ValueError(name)
        body += f"\n- [{name}]({path}) {description}\n"
        files[path] = method.lstrip().encode()
        for template in source.parent.glob("*.md"):
            if template != source:
                files[f"references/{name}/{template.name}"] = template.read_bytes()
        if "(decision-log.md)" in method and f"references/{name}/decision-log.md" not in files:
            raise ValueError(f"Missing decision log for {name}")
        count += 1
    if count != 25:
        raise ValueError("Review the method count and update the description")

    files["scripts/continuity.py"] = (HERE / "continuity.py").read_bytes()
    files["references/continuity.md"] = (HERE / "continuity.md").read_bytes()
    files["SKILL.md"] = f"---\nname: {NAME}\ndescription: {DESCRIPTION}\n---\n\n{body}".encode()
    out.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(out, "w") as archive:
        for path, data in sorted(files.items()):
            entry = ZipInfo(f"{NAME}/{path}")
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data, compress_type=ZIP_DEFLATED)
    return out


if __name__ == "__main__":
    print(build(HERE / f"{NAME}.zip"))

