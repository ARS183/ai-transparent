#!/usr/bin/env python3
"""AI-Transparent helper: draft or check an AI-TRANSPARENT.md from git history.

Reads commit trailers (Assisted-by, Co-Authored-By, Generated-by) to find
commits where AI tools were credited, then:

  draft  -> prints a draft AI-TRANSPARENT.md with a suggested level
  check  -> validates AI-TRANSPARENT.md and warns if git history disagrees

The suggested level is a starting point, not a verdict. Trailers only show
what people chose to credit; a human must confirm the final level.

Usage:
  python3 scripts/ai_transparent.py draft  [--repo PATH] [--write]
  python3 scripts/ai_transparent.py check  [--repo PATH]

Standard library only. Python 3.8+.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

SPEC_VERSION = "0.1"
LEVELS = ["human", "assisted", "co-created", "generated"]
REVIEWS = ["full", "partial", "none"]

# Trailer keys that always mean AI involvement.
AI_KEYS = {"assisted-by", "generated-by", "ai-assisted-by"}
# For Co-Authored-By, only count names/emails that look like AI tools.
# Names that are also common human names (Claude, Devin) only count with a
# product/model qualifier or a vendor email domain.
AI_NAME_PATTERN = re.compile(
    r"\b(?:anthropic|copilot|openai|chatgpt|gpt-?\d|codex|gemini|google bard|"
    r"cursor|aider|windsurf|codeium|tabnine|amazon q|codewhisperer|"
    r"llama|mistral|deepseek|grok|qwen|sourcegraph|ai-agent|"
    r"claude(?: code|[ -](?:opus|sonnet|haiku|fable)|-\d)|devin ai|cognition\.ai)\b",
    re.IGNORECASE,
)

# Text left over from the template or from `draft`: a file still containing
# any of these has not been filled in yet.
PLACEHOLDERS = [
    "Replace this with",
    "Tool name (model)",
    "Draft from git history",
    "Describe what AI did here",
]

COMMIT_MARK = "@@AIT-COMMIT@@"
TRAILER_END = "@@AIT-END@@"


def git_log(repo):
    fmt = f"{COMMIT_MARK}%H%n%(trailers:unfold,only)%n{TRAILER_END}"
    try:
        proc = subprocess.run(
            ["git", "-C", str(repo), "log", "--no-merges", f"--format={fmt}", "--numstat"],
            capture_output=True, text=True,
        )
    except FileNotFoundError:
        sys.exit("error: git is not installed or not on PATH.")
    if proc.returncode != 0:
        if "does not have any commits" in proc.stderr:
            return ""
        sys.exit(f"error: could not read git history in {repo}: {proc.stderr.strip()}")
    return proc.stdout


def parse_commits(log_text):
    """Yield (trailers: list[(key, value)], lines_changed: int) per commit."""
    for block in log_text.split(COMMIT_MARK)[1:]:
        head, _, rest = block.partition(TRAILER_END)
        trailer_lines = head.splitlines()[1:]  # first line is the hash
        trailers = []
        for line in trailer_lines:
            if ":" in line:
                key, value = line.split(":", 1)
                trailers.append((key.strip().lower(), value.strip()))
        lines = 0
        for row in rest.splitlines():
            parts = row.split("\t")
            if len(parts) >= 3 and parts[0].isdigit() and parts[1].isdigit():
                lines += int(parts[0]) + int(parts[1])
        yield trailers, lines


def ai_tools_in(trailers):
    tools = []
    for key, value in trailers:
        if key in AI_KEYS:
            tools.append(value)
        elif key == "co-authored-by" and AI_NAME_PATTERN.search(value):
            tools.append(value)
    return tools


def clean_tool(value):
    """'Claude Opus 5.5 <noreply@anthropic.com>' -> 'Claude Opus 5.5'.
    Kernel style 'Claude:claude-opus-5-5 sparse' -> 'Claude (claude-opus-5-5)'."""
    value = re.sub(r"\s*<[^>]*>\s*$", "", value).strip()
    first = value.split()[0] if value else value
    if ":" in first and " " not in first:
        agent, model = first.split(":", 1)
        return f"{agent} ({model})" if model else agent
    return value


def analyze(repo):
    total_lines = ai_lines = commits = ai_commits = 0
    tools = {}
    for trailers, lines in parse_commits(git_log(repo)):
        commits += 1
        total_lines += lines
        found = ai_tools_in(trailers)
        if found:
            ai_commits += 1
            ai_lines += lines
            for t in found:
                name = clean_tool(t)
                tools[name] = tools.get(name, 0) + 1
    share = (ai_lines / total_lines) if total_lines else (ai_commits / commits if commits else 0.0)
    return {
        "commits": commits,
        "ai_commits": ai_commits,
        "total_lines": total_lines,
        "ai_lines": ai_lines,
        "share": share,
        "tools": sorted(tools, key=lambda k: -tools[k]),
    }


def suggest_level(share, ai_commits):
    if ai_commits == 0:
        return "human"
    if share < 0.25:
        return "assisted"
    if share < 0.75:
        return "co-created"
    return "generated"


def render_draft(stats):
    level = suggest_level(stats["share"], stats["ai_commits"])
    tools = stats["tools"] or []
    if tools:
        quoted = (t.replace("\\", "\\\\").replace('"', '\\"') for t in tools)
        tools_block = "tools:\n" + "\n".join(f'  - "{t}"' for t in quoted)
    else:
        tools_block = "tools: []"
    pct = round(stats["share"] * 100)
    return f"""---
ai-transparent: "{SPEC_VERSION}"
level: {level}          # human | assisted | co-created | generated
{tools_block}
review: full            # full | partial | none  <- CONFIRM THIS
scope: whole project
---

# AI-Transparent

> Using AI is not a shame. It can be transparent.

## How AI was used

<!-- Draft from git history: {stats['ai_commits']} of {stats['commits']} commits
     (~{pct}% of changed lines) credit an AI tool in their trailers.
     Trailers only show what people chose to credit. Edit this section
     in plain words, then delete this comment. -->

Describe what AI did here (for example: "AI wrote first drafts of the parser;
humans redesigned the API and wrote the tests").

## Who is accountable

The maintainers listed in this repository reviewed this work and are
responsible for it.

## Our pledge

We follow the AI-Transparent pledge v{SPEC_VERSION}:

1. **Disclose.** We say plainly how AI was used.
2. **Own it.** A human reviews and is accountable for what we publish.
3. **Respect.** We judge work by its quality, not by whether AI helped.
   We never shame or penalize anyone for honest disclosure.
"""


FRONTMATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)


def read_frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = FRONTMATTER.match(text)
    if not m:
        return None
    data = {}
    for line in m.group(1).splitlines():
        line = line.split("#", 1)[0].rstrip()
        if not line or line.startswith(" ") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def cmd_check(repo):
    path = Path(repo) / "AI-TRANSPARENT.md"
    if not path.exists():
        print(f"FAIL: {path} not found. Run 'draft --write' to create one.")
        return 1
    fm = read_frontmatter(path)
    if fm is None:
        print("FAIL: AI-TRANSPARENT.md has no YAML frontmatter (--- block at top).")
        return 1
    problems = []
    if "ai-transparent" not in fm:
        problems.append("missing 'ai-transparent' (spec version)")
    if fm.get("level") not in LEVELS:
        problems.append(f"'level' must be one of {LEVELS}, got {fm.get('level')!r}")
    if fm.get("review") not in REVIEWS:
        problems.append(f"'review' must be one of {REVIEWS}, got {fm.get('review')!r}")
    text = path.read_text(encoding="utf-8")
    if not re.search(r"^##\s+How AI was used\s*$", text, re.MULTILINE | re.IGNORECASE):
        problems.append("missing required section '## How AI was used'")
    left = [p for p in PLACEHOLDERS if p in text]
    if left:
        problems.append(f"template placeholder text still present: {left}; write your own description")
    if problems:
        for p in problems:
            print(f"FAIL: {p}")
        return 1
    stats = analyze(repo)
    print(f"OK: AI-TRANSPARENT.md valid (level: {fm['level']}, review: {fm['review']}).")
    if fm["level"] == "human" and stats["ai_commits"] > 0:
        print(
            f"WARN: level is 'human' but {stats['ai_commits']} commit(s) credit an AI tool "
            f"({', '.join(stats['tools'][:3])}). Consider updating the level."
        )
    return 0


def main():
    parser = argparse.ArgumentParser(description="Draft or check AI-TRANSPARENT.md")
    parser.add_argument("command", choices=["draft", "check"])
    parser.add_argument("--repo", default=".", help="path to git repository (default: .)")
    parser.add_argument("--write", action="store_true", help="draft: write AI-TRANSPARENT.md instead of printing")
    args = parser.parse_args()

    if args.command == "check":
        sys.exit(cmd_check(args.repo))

    draft = render_draft(analyze(args.repo))
    if args.write:
        target = Path(args.repo) / "AI-TRANSPARENT.md"
        if target.exists():
            sys.exit(f"error: {target} already exists; not overwriting.")
        target.write_text(draft, encoding="utf-8")
        print(f"wrote {target}. Review it, then commit.")
    else:
        sys.stdout.write(draft)


if __name__ == "__main__":
    main()
