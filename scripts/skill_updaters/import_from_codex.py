import argparse
import shutil
from pathlib import Path


def copy_item(src: Path, dst: Path) -> None:
    if src.is_dir():
        shutil.copytree(src, dst, dirs_exist_ok=True)
    else:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)


def resolve_source(repo_root: Path, skill_name: str) -> Path:
    candidates = [
        repo_root / ".codex" / "skills" / skill_name,
        Path.home() / ".codex" / "skills" / skill_name,
    ]

    for candidate in candidates:
        if (candidate / "SKILL.md").exists():
            return candidate

    checked = ", ".join(str(path) for path in candidates)
    raise FileNotFoundError(f"Skill '{skill_name}' not found. Checked: {checked}")


def cleanup_local_codex_source(repo_root: Path, source_root: Path) -> None:
    local_skill_root = repo_root / ".codex" / "skills"
    try:
        source_root.relative_to(local_skill_root)
    except ValueError:
        return

    shutil.rmtree(source_root, ignore_errors=True)

    current = source_root.parent
    stop_at = repo_root
    while current != stop_at and current.exists():
        try:
            next(current.iterdir())
            break
        except StopIteration:
            current.rmdir()
            current = current.parent


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skill", required=True)
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[2]
    source_root = resolve_source(repo_root, args.skill)
    target_root = repo_root / "skills" / args.skill

    if target_root.exists():
        shutil.rmtree(target_root)
    target_root.mkdir(parents=True, exist_ok=True)

    preferred_names = ["SKILL.md", "agents", "assets", "references", "scripts"]
    copied = set()

    for name in preferred_names:
        src = source_root / name
        if src.exists():
            copy_item(src, target_root / name)
            copied.add(name)

    for item in source_root.iterdir():
        if item.name in copied:
            continue
        if item.name == args.skill and item.is_dir():
            continue
        copy_item(item, target_root / item.name)

    cleanup_local_codex_source(repo_root, source_root)

    print(f"Normalized {args.skill} -> {target_root}")
    print(f"Imported from: {source_root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
