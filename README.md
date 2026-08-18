# Agent Worktree Guard

Small offline safety utility for AI coding agents.

It reports the exact Git root, branch, HEAD, and worktree state a process is operating in. This targets a class of agent/worktree problems reported by Claude Code users.

## Use
```bash
pip install -e .
worktree-guard .
worktree-guard . --json
```

It never changes branches or files.

MIT license.
