# AI-Transparent Specification v0.1 (draft)

> Using AI is not a shame. It can be transparent.

AI-Transparent is a short, voluntary pledge with two sides:

- **People who make things** say plainly how AI was used, and a human stays accountable.
- **People who review, maintain, or read** judge the work on its quality. They never shame or penalize honest disclosure.

The AI-disclosure schemes we reviewed cover only the first side. The second side is the reason this one exists: disclosure only becomes normal when it is safe.

AI-Transparent is **not a license**. It grants and restricts no rights. Use it next to any license (MIT, Apache-2.0, GPL, CC BY, and so on). Your license stays unchanged.

---

## 1. The pledge

Adopters commit to three things.

1. **Disclose.** We say plainly how AI was used in our work.
2. **Own it.** A human reviews what we publish and is accountable for it.
3. **Respect.** We judge work by its quality, correctness, and the human accountability behind it, not by whether AI helped. We never shame, reject, or penalize anyone *because they disclosed* AI use.

### What "Respect" does and does not mean

- A project **may** still limit AI use, for example for legal, licensing, or safety reasons. If it does, it states the rule up front and applies it to everyone equally.
- When a contribution breaks a stated rule, it can be declined **for that rule**. The person who disclosed honestly is not treated as having done something shameful, and gets the same courtesy as anyone else whose contribution doesn't fit.
- Quality bars apply to all work equally. Low-quality work can be rejected whether or not AI was involved.
- Hiding AI use where a project asks for disclosure is a trust problem. **Disclosed** use never is.

---

## 2. Levels

Pick the level that best describes the work as a whole (or each part, see §4).

| Level | Meaning |
|---|---|
| `human` | No generative AI was used to produce the content. |
| `assisted` | Humans produced the work. AI helped with suggestions, autocomplete, editing, translation, search, or review. |
| `co-created` | Humans and AI each produced substantial parts. Humans directed the work. |
| `generated` | AI produced most of the content, directed by humans. |

Plus a separate **review** field, because "who checked it" matters as much as "who wrote it":

| Review | Meaning |
|---|---|
| `full` | A human reviewed all AI-produced content. |
| `partial` | A human reviewed some of it (say which in the notes). |
| `none` | AI-produced content has not been reviewed by a human yet. |

Levels describe the process, not quality. A `generated` project with `review: full` can be excellent, and a `human` project can be poor. **All levels are equally valid to declare.** Badges use the same color for every level on purpose.

---

## 3. The file: `AI-TRANSPARENT.md`

Put it in the repository root, next to `LICENSE`.

```markdown
---
ai-transparent: "0.1"        # spec version (required)
level: co-created            # human | assisted | co-created | generated (required)
review: full                 # full | partial | none (required)
tools:                       # optional; what you used
  - "Claude (claude-opus-5-5)"
scope: whole project         # optional; or describe what this covers
---

# AI-Transparent

## How AI was used
Plain words. For example: "AI wrote first drafts of the parser and docs;
humans designed the API, rewrote the error handling, and wrote the tests."

## Who is accountable
The maintainers of this repository reviewed this work and are responsible for it.

## Our pledge
We follow the AI-Transparent pledge v0.1: Disclose. Own it. Respect.
```

Required: the frontmatter fields `ai-transparent`, `level`, `review`, plus the "How AI was used" section. Everything else is optional.

---

## 4. Per-part disclosure (optional)

If levels differ across a project, list them in the notes or add a `parts` list:

```yaml
parts:
  - path: src/
    level: assisted
  - path: docs/
    level: generated
    review: partial
```

---

## 5. Commit trailers

Disclosure works best close to the change. Use one of these trailers in commit messages:

```
Assisted-by: Claude:claude-opus-5-5
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
```

- `Assisted-by: AGENT:MODEL [TOOLS]` follows the Linux kernel's format.
- `Co-Authored-By:` is what several AI coding tools already add automatically.

The helper script `scripts/ai_transparent.py` reads these trailers to **draft** an `AI-TRANSPARENT.md` with a suggested level. Its **check** command validates the file (required fields, required section, no leftover template text) and warns when the file declares `human` while commit trailers credit an AI tool. Trailers are evidence, not proof. A human confirms the final level.

---

## 6. One-line statement (papers, posts, PRs, anything)

Where a file doesn't fit, use one line:

```
AI-Transparent v0.1 · level: assisted · tools: Claude (editing) · review: full
```

This works in an acknowledgments section, a blog footer, a PR description, or a slide.

---

## 7. Combining with a license

Write it next to your license, never inside it:

```
License: MIT · AI-Transparent v0.1
```

Do **not** edit the text of MIT or any other license to add AI terms. A modified license loses its standard (OSI/SPDX) identity, and many companies' legal teams will block it.

---

## 8. Crosswalk to other schemes

AI-Transparent is designed to sit alongside existing schemes, not replace them. This crosswalk is **unofficial**: it has not been reviewed or endorsed by the schemes listed. The mappings are approximate, so check each scheme's own definitions.

| AI-Transparent | AI-DECLARATION.md | AI Usage Scale | Linux kernel |
|---|---|---|---|
| `human` | `none` | 0 Human | no trailer |
| `assisted` | `hint`, `assist` | 1 Assisted | `Assisted-by:` |
| `co-created` | `pair` | 2 Co-created | `Assisted-by:` |
| `generated` | `copilot`, `auto` | 3 Directed, 4 Prompted, 5 Automated | `Assisted-by:` |
| `review: none` | (often `auto`) | 5 Automated | n/a (human must sign off) |

Already use one of these? Keep it. Add the **Respect** pledge (§1) to your project, and optionally an `AI-TRANSPARENT.md` that points to your existing declaration.

---

## 9. What this is not

- **Not a license.** No legal obligations are created.
- **Not verification.** Declarations are made in good faith. The git-trailer check catches obvious mismatches only.
- **Not a quality label.** Levels describe process, not quality.
- **Not a ban or an endorsement.** Projects decide their own AI policies. The pledge only asks that those policies be stated openly and that honesty is never punished.

---

## Versioning

- `0.x` versions are drafts open to change through public discussion.
- `1.0` will be frozen. Later versions will keep the four levels and three review values stable so old declarations stay valid.

This specification text is dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Copy it, adapt it, translate it.
