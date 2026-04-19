import argparse
import shlex
import shutil
import subprocess
import sys
import os
from pathlib import Path
import tomllib


def load_config(path: Path) -> dict:
    if not path.exists():
        return {"skills": []}
    with path.open("rb") as f:
        return tomllib.load(f)


def dump_config(path: Path, skills: list[dict]) -> None:
    lines: list[str] = []
    for skill in skills:
        lines.append("[[skills]]")
        lines.append(f'name = "{skill["name"]}"')
        if "description" in skill:
            description = skill["description"].replace("\\", "\\\\").replace('"', '\\"')
            lines.append(f'description = "{description}"')
        lines.append(f'enabled = {"true" if skill.get("enabled", True) else "false"}')
        for key in ("install_command", "update_command"):
            lines.append(f"{key} = [")
            for part in skill.get(key, []):
                escaped = part.replace("\\", "\\\\").replace('"', '\\"')
                lines.append(f'  "{escaped}",')
            lines.append("]")
        lines.append("")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def list_skills(repo_root: Path, config_path: Path) -> int:
    data = load_config(config_path)
    configured = {skill["name"]: skill for skill in data.get("skills", [])}
    skills_dir = repo_root / "skills"
    local_dirs = sorted(
        path.name for path in skills_dir.iterdir() if path.is_dir()
    ) if skills_dir.exists() else []

    if not configured and not local_dirs:
        print("No skills found.")
        return 0

    print("Known skills:")
    if configured:
        for name, skill in sorted(configured.items()):
            enabled = "enabled" if skill.get("enabled", True) else "disabled"
            installed = "installed" if name in local_dirs else "not-installed"
            description = skill.get("description", "")
            suffix = f" - {description}" if description else ""
            print(f"  - {name} ({enabled}, {installed}){suffix}")
    else:
        print("  (none)")

    print("Local skills directory:")
    if local_dirs:
        for name in local_dirs:
            marker = "configured" if name in configured else "untracked"
            print(f"  - {name} ({marker})")
    else:
        print("  (none)")

    return 0


def normalize_command(raw_command: list[str]) -> list[str]:
    if not raw_command:
        raise ValueError("Empty command is not allowed.")
    command = list(raw_command)
    if command[0] == "python":
        command[0] = sys.executable
    elif os.name == "nt":
        resolved = shutil.which(command[0])
        if resolved:
            command[0] = resolved
        else:
            for suffix in (".cmd", ".exe", ".bat"):
                resolved = shutil.which(command[0] + suffix)
                if resolved:
                    command[0] = resolved
                    break
        if command[0] == raw_command[0]:
            raise FileNotFoundError(f"Command not found in PATH: {raw_command[0]}")
    return command


def run_command(command: list[str], repo_root: Path, label: str) -> int:
    normalized = normalize_command(command)
    printable = " ".join(shlex.quote(part) for part in normalized)
    print(f"  {label}: {printable}")
    result = subprocess.run(normalized, cwd=repo_root)
    return result.returncode


def add_skill(repo_root: Path, config_path: Path, skill_name: str) -> int:
    data = load_config(config_path)
    skills = data.get("skills", [])
    matched = next((skill for skill in skills if skill.get("name") == skill_name), None)
    if not matched:
        print(f"Unknown skill: {skill_name}", file=sys.stderr)
        return 1

    install_command = matched.get("install_command", [])
    update_command = matched.get("update_command") or matched.get("command", [])

    if not install_command:
        print(f"Skill '{skill_name}' does not define an install command.", file=sys.stderr)
        return 1

    print(f"Adding skill: {skill_name}")
    try:
        install_code = run_command(install_command, repo_root, "install")
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    if install_code != 0:
        print(f"Install failed for: {skill_name}", file=sys.stderr)
        return install_code

    if update_command:
        try:
            update_code = run_command(update_command, repo_root, "update")
        except FileNotFoundError as exc:
            print(str(exc), file=sys.stderr)
            return 1
        if update_code != 0:
            print(f"Update failed after install for: {skill_name}", file=sys.stderr)
            return update_code

    print(f"Added skill: {skill_name}")
    return 0


def delete_skill(repo_root: Path, config_path: Path, skill_name: str) -> int:
    data = load_config(config_path)
    skills = data.get("skills", [])
    filtered = [skill for skill in skills if skill.get("name") != skill_name]
    removed_from_config = len(filtered) != len(skills)

    if removed_from_config:
        dump_config(config_path, filtered)

    skill_dir = repo_root / "skills" / skill_name
    removed_dir = False
    if skill_dir.exists():
        shutil.rmtree(skill_dir)
        removed_dir = True

    if not removed_from_config and not removed_dir:
        print(f"Skill not found: {skill_name}", file=sys.stderr)
        return 1

    print(f"Deleted skill: {skill_name}")
    if removed_from_config:
        print("  removed from config")
    if removed_dir:
        print(f"  removed directory: {skill_dir}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="action", required=True)

    subparsers.add_parser("list")

    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("--skill", required=True)

    delete_parser = subparsers.add_parser("delete")
    delete_parser.add_argument("--skill", required=True)

    args = parser.parse_args()
    repo_root = Path(__file__).resolve().parent.parent
    config_path = repo_root / "config" / "skills.toml"

    if args.action == "list":
        return list_skills(repo_root, config_path)
    if args.action == "add":
        return add_skill(repo_root, config_path, args.skill)
    if args.action == "delete":
        return delete_skill(repo_root, config_path, args.skill)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
