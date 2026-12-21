"""Offline structure check. Optionally compare a skill ZIP with this checkout."""
import re
import sys
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
skill = root / "skills" / "academic-manuscript-review"


def check(condition, message):
    if not condition:
        raise SystemExit(message)


def files(base):
    for path in base.rglob("*"):
        if ".git" in path.parts:
            continue
        check(not path.is_symlink(), f"Symlink: {path}")
        if path.is_file():
            yield path


main = (skill / "SKILL.md").read_text(encoding="utf-8")
check(main.startswith("---\nname: " + skill.name + "\ndescription: "), "Unexpected frontmatter")
check("\n---\n" in main, "Unclosed frontmatter")
ui = (skill / "agents/openai.yaml").read_text(encoding="utf-8")
check("$" + skill.name in ui and "default_prompt:" in ui, "Missing invocation")
check((skill / "LICENSE").read_bytes() == (root / "LICENSE").read_bytes(), "License mismatch")

links = 0
for path in files(root):
    if path.suffix.lower() not in {".md", ".cff", ".yaml", ".csv", ".py"} and path.name not in {"LICENSE", ".gitignore"}:
        continue
    content = path.read_text(encoding="utf-8")
    check(not re.search(r"(?i)(?:[a-z]:[\\/](?:users|windows)[\\/]|/(?:users|home)/[^/\s]+/|sk-[a-z0-9_-]{24,}|gh[pousr]_[a-z0-9]{25,})", content), f"Possible private string: {path}")
    if path.suffix != ".md":
        continue
    boundary = skill if skill in path.parents else root
    for target in re.findall(r"\]\(([^)]+)\)", content):
        if target.startswith("https://"):
            check(boundary != skill, f"External skill dependency: {path}")
            continue
        relative = target.partition("#")[0]
        if not relative:
            continue
        dest = (path.parent / relative).resolve()
        check(not Path(relative).is_absolute() and dest.is_relative_to(boundary) and dest.is_file(),
              f"Invalid link: {path} -> {target}")
        links += 1

expected = {p.relative_to(skill.parent).as_posix(): p.read_bytes() for p in files(skill)}
for member in expected:
    check(member.endswith((".md", ".yaml", "/LICENSE")), f"Unexpected skill file: {member}")
if len(sys.argv) == 2:
    with zipfile.ZipFile(sys.argv[1]) as archive:
        check(sorted(archive.namelist()) == sorted(expected), "ZIP member mismatch")
        for name, data in expected.items():
            check(archive.read(name) == data, f"Different bytes: {name}")
    print("ZIP names and bytes match")
print(f"{len(expected)} skill files, {links} local file links checked")
print("No behavior, rights, remote URL or full YAML validation implied.")
