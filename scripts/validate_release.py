"""Fast, offline checks for the published PMO Skills package."""
from __future__ import annotations

import json
import pathlib
import re
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
PLUGIN = "plugins/ondatrace-pmo-skills"
ERRORS: list[str] = []


def check(condition: bool, message: str) -> None:
    if not condition:
        ERRORS.append(message)


def main() -> int:
    manifest = json.loads((ROOT / PLUGIN / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    declared = manifest["skills"]
    check(bool(re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"])), "Invalid semantic version")
    check(len(declared) == len(set(declared)), "Duplicate skill in plugin manifest")
    actual = sorted((ROOT / PLUGIN).glob("skills/*/*/SKILL.md"))
    expected = {str(p.parent.relative_to(ROOT / PLUGIN)).replace("\\", "/") for p in actual}
    agents = {"skills/ondatrace-shared-memory", "skills/work-hub"}
    expected.update(agents)
    with zipfile.ZipFile(DIST / "pmo-skills-with-agents.zip") as z:
        check(z.testzip() is None, "Plugin ZIP failed integrity check")
        check(json.loads(z.read(".claude-plugin/plugin.json")) == manifest, "Stale manifest")
        for folder in expected:
            check(folder + "/SKILL.md" in z.namelist(), f"Missing plugin skill {folder}")
        for folder in agents:
            check(folder + "/LICENSE" in z.namelist(), f"Missing license for {folder}")
        check("skills/ondatrace-shared-memory/resources/agents/risk.md" in z.namelist(), "Missing risk agent")
        check("skills/work-hub/scripts/hub.py" in z.namelist(), "Missing workspace CLI")
        import tempfile
        import subprocess
        with tempfile.TemporaryDirectory() as tmp:
            z.extractall(tmp)
            subprocess.run([sys.executable, "skills/work-hub/scripts/hub.py", "--help"], cwd=tmp, check=True)
    declared_set = {p.removeprefix("./") for p in declared}
    check(declared_set == expected, f"Manifest mismatch: missing={sorted(expected-declared_set)}, extra={sorted(declared_set-expected)}")

    feedback = (ROOT / "FEEDBACK.md").read_bytes()
    names: set[str] = set()
    for skill in actual:
        raw = skill.read_text(encoding="utf-8")
        rel = skill.relative_to(ROOT)
        name = skill.parent.name
        check(name not in names, f"Duplicate skill name: {name}")
        names.add(name)
        check(raw.startswith("---\n"), f"{rel}: missing YAML frontmatter")
        head = raw.split("---", 2)[1] if raw.startswith("---\n") and raw.count("---") >= 2 else ""
        match = re.search(r"^name:\s*(.+)$", head, re.M)
        check(bool(match) and match.group(1).strip() == name, f"{rel}: frontmatter name mismatch")
        check(bool(re.search(r"^description:\s*\S", head, re.M)), f"{rel}: missing description")
        check("## Learn from corrections (user-controlled)" in raw, f"{rel}: missing personal learning guidance")
        if name == "ask-justin":
            continue
        package = DIST / f"{name}.zip"
        check(package.is_file(), f"Missing package {package.name}")
        if package.is_file():
            with zipfile.ZipFile(package) as z:
                check(z.testzip() is None, f"Corrupted ZIP {package.name}")
                feedback_path = f"{name}/FEEDBACK.md"
                check(feedback_path in z.namelist() and z.read(feedback_path) == feedback,
                      f"Missing or stale feedback link in {package.name}")
                check(f"{name}/SKILL.md" in z.namelist(), f"Missing SKILL.md in {package.name}")
                if f"{name}/SKILL.md" in z.namelist():
                    check(z.read(f"{name}/SKILL.md") == skill.read_bytes(), f"Stale skill contents in {package.name}")

    packages = {p.name for p in DIST.glob("*.zip")} - {"pmo-skills-with-agents.zip", "pmo-skills-all.zip", "pmo-skills.zip"}
    expected_packages = {f"{p.parent.name}.zip" for p in actual if p.parent.name != "ask-justin"}
    check(packages == expected_packages, "Individual ZIP files do not match source skill list")
    bundle = DIST / "pmo-skills-all.zip"
    check(bundle.is_file(), "Missing all-skills ZIP")
    if bundle.is_file():
        with zipfile.ZipFile(bundle) as z:
            check(set(z.namelist()) == expected_packages | {"FEEDBACK.md"}, "All-skills ZIP is incomplete")
            check(z.testzip() is None, "All-skills ZIP failed integrity check")
    one = DIST / "pmo-skills.zip"
    check(one.is_file(), "Missing one-upload skill pmo-skills.zip")
    if one.is_file():
        with zipfile.ZipFile(one) as z:
            check(z.testzip() is None, "One-upload skill ZIP failed integrity check")
            listed = set(z.namelist())
            check("pmo-skills/SKILL.md" in listed, "One-upload skill is missing its SKILL.md")
            check(z.read("pmo-skills/FEEDBACK.md") == feedback if "pmo-skills/FEEDBACK.md" in listed else False,
                  "One-upload skill has a missing or stale feedback link")
            if "pmo-skills/SKILL.md" in listed:
                router = z.read("pmo-skills/SKILL.md").decode("utf-8")
                head = router.split("---", 2)[1] if router.startswith("---\n") else ""
                check(re.search(r"^name:\s*pmo-skills\s*$", head, re.M) is not None, "One-upload skill has the wrong name")
                desc = re.search(r"^description:\s*(.+)$", head, re.M)
                check(bool(desc) and len(desc.group(1).strip()) <= 1024, "One-upload skill description missing or over 1024 characters")
            for skill in actual:
                name = skill.parent.name
                if name == "ask-justin":
                    continue
                arc = f"pmo-skills/skills/{name}/SKILL.md"
                check(arc in listed and z.read(arc) == skill.read_bytes(), f"One-upload skill missing or stale: {name}")
                if "pmo-skills/SKILL.md" in listed:
                    check(f"skills/{name}/SKILL.md" in router, f"One-upload skill index missing {name}")
    combined = DIST / "pmo-skills-all.md"
    check(combined.is_file(), "Missing combined Markdown")
    if combined.is_file():
        text = combined.read_text(encoding="utf-8")
        check(feedback.decode("utf-8").split("\n\n", 1)[1].strip() in text,
              "Combined Markdown missing feedback link")
        check(f"Version {manifest['version']}." in text, "Combined Markdown has wrong version")
        for name in sorted(names - {"ask-justin"}):
            check(f"SKILL: {name}" in text, f"Combined Markdown missing {name}")

    if ERRORS:
        for error in ERRORS:
            print("FAIL:", error, file=sys.stderr)
        return 1
    print(f"PASS: {len(actual)} skill sources, {len(expected_packages)} upload ZIPs, bundle and combined Markdown")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
