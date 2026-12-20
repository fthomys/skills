# Skills

Claude Code skills I wrote for myself. Take what you like.

| Skill | What it does |
| --- | --- |
| [better-compact](skills/better-compact/SKILL.md) | Writes a complete `/compact` command for the current session, ready to paste |

## Install

Needs Python 3.8 or newer, nothing else.

```
python install.py                          # all skills, for every project
python install.py better-compact           # only the named ones
python install.py --project PATH           # into PATH/.claude/skills instead
python install.py --list                   # what is here and what is installed
python install.py --force better-compact   # replace a copy that differs
```

Without `--project` the skills go to `~/.claude/skills`, or to
`$CLAUDE_CONFIG_DIR/skills` if that is set. They are copied, so run the
installer again after a `git pull`. A copy that differs from this repository is
only replaced with `--force`, because the difference may be your own edit.

In Claude Code, type `/better-compact` or ask for it.

## Add a skill

1. Create `skills/<name>/SKILL.md`. The front matter needs `name`, the same as
   the folder, and `description`, which says when Claude should use the skill.
2. Put scripts and references the skill needs into the same folder.
3. Add a line to the table above.

## License

[MIT](LICENSE). I don't accept contributions, see [CONTRIBUTING.md](CONTRIBUTING.md).
