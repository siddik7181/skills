# skills

My Claude Code skills.

## Install all of them

```bash
npx skills add siddik7181/skills --skill '*' -a claude-code -g
```

Then start a new Claude Code session.

- Needs Node 22.20 or newer.
- This repo is private. You need read access to it, and a git login on your machine (`gh auth login` or an SSH key).
- `-g` installs for all your projects. Leave it out to install into the current project only.
- A skill you already have under the same name gets replaced.

## Install one

```bash
npx skills add siddik7181/skills --skill leetcode -a claude-code -g
```

## Get updates

```bash
npx skills update -g
```

This also updates your other global skills that were installed with `npx skills`.

## Without Node

```bash
git clone git@github.com:siddik7181/skills.git
mkdir -p ~/.claude/skills
cp -Rp skills/skills/* ~/.claude/skills/
```

## The skills

| Skill | What it does | How it runs |
| --- | --- | --- |
| `bloodshot-video` | Makes a product video as code, with voice-over and music | Claude picks it, or `/bloodshot-video` |
| `implement-feature` | Research-first steps for building a feature in opal-app | Claude picks it, or `/implement-feature` |
| `leetcode` | LeetCode tutor that lets you do the thinking | `/leetcode` only |
| `performance-review` | Checks branch changes for speed and memory risks | `/performance-review` only |
| `quality-pattern-review` | Checks branch changes against the codebase's patterns | `/quality-pattern-review` only |
| `security-review` | Checks branch changes for security problems | `/security-review` only |
| `test-review` | Checks test coverage of branch changes | `/test-review` only |

## Before you use them

- `bloodshot-video` needs an Apple Silicon Mac and `ffmpeg`. Voice-over also needs `gcloud` and a Google Cloud project. Install it with `-g`, because its commands point at `~/.claude/skills/bloodshot-video/`.
- `implement-feature` is written for opal-app on my own Mac and has my local path in it. Edit it before using it anywhere else.
