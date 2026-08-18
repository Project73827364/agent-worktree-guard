import argparse, json, subprocess
from pathlib import Path

def git(root, *args):
    p = subprocess.run(["git", "-C", str(root), *args], text=True, capture_output=True)
    if p.returncode:
        raise RuntimeError(p.stderr.strip() or "git command failed")
    return p.stdout.strip()

def inspect(root):
    root = Path(root).resolve()
    top = Path(git(root, "rev-parse", "--show-toplevel")).resolve()
    branch = git(root, "branch", "--show-current")
    head = git(root, "rev-parse", "HEAD")
    common = Path(git(root, "rev-parse", "--git-common-dir")).resolve()
    git_dir = Path(git(root, "rev-parse", "--git-dir")).resolve()
    return {"root": str(top), "branch": branch, "head": head, "git_dir": str(git_dir), "common_git_dir": str(common), "is_worktree": git_dir != common}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path", nargs="?", default=".")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    try:
        result = inspect(args.path)
    except (RuntimeError, OSError) as e:
        ap.error(str(e))
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Worktree: {'YES' if result['is_worktree'] else 'NO'}")
        print(f"Root: {result['root']}")
        print(f"Branch: {result['branch'] or '(detached HEAD)'}")
        print(f"HEAD: {result['head']}")
        print(f"Git dir: {result['git_dir']}")
if __name__ == "__main__":
    main()
