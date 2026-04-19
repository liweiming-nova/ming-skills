import shlex
import subprocess
import sys
from pathlib import Path
import tomllib


def load_config(config_path: Path) -> list[dict]:
    with config_path.open("rb") as f:
        data = tomllib.load(f)
    return data.get("skills", [])


def normalize_command(raw_command: list[str]) -> list[str]:
    if not raw_command:
        raise ValueError("Empty command is not allowed.")
    command = list(raw_command)
    if command[0] == "python":
        command[0] = sys.executable
    return command


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    config_path = repo_root / "config" / "skills.toml"
    if not config_path.exists():
        print(f"Config file not found: {config_path}", file=sys.stderr)
        return 1

    skills = load_config(config_path)
    if not skills:
        print("No skills configured.")
        return 0

    failures: list[str] = []

    for skill in skills:
        if not skill.get("enabled", True):
            continue

        name = skill.get("name", "<unknown>")
        command = normalize_command(skill.get("update_command") or skill.get("command", []))
        printable = " ".join(shlex.quote(part) for part in command)

        print(f"[update] {name}")
        print(f"  command: {printable}")

        result = subprocess.run(command, cwd=repo_root)
        if result.returncode != 0:
            failures.append(name)
            print(f"  status: failed ({result.returncode})", file=sys.stderr)
        else:
            print("  status: ok")

    if failures:
        print(f"Update failed for: {', '.join(failures)}", file=sys.stderr)
        return 1

    print("All configured skills updated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
