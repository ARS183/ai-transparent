# AI-Transparent

> **Using AI is not a shame. It can be transparent.**

[![AI-Transparent: generated](https://img.shields.io/badge/AI--Transparent-generated-5b6ee1)](AI-TRANSPARENT.md)

AI-Transparent is a one-page pledge you add next to your license. It has two sides:

| If you **make** things | If you **review, maintain, or read** |
|---|---|
| **Disclose** how AI was used, in plain words. | **Respect**: judge work by its quality. |
| **Own it**: a human reviews and is accountable. | Never shame or penalize honest disclosure. |

The disclosure schemes we reviewed ask people to admit AI use. AI-Transparent also asks everyone else to make admitting it safe. Without that, people hide AI use instead of disclosing it.

It is **not a license** and it changes nothing about yours:

```
License: MIT · AI-Transparent v0.1
```

---

## Adopt it in 60 seconds

1. Copy [`templates/AI-TRANSPARENT.md`](templates/AI-TRANSPARENT.md) into your repo root.
2. Set `level` and `review`, and write one or two sentences on how AI was used.
3. Add the badge to your README:

```markdown
[![AI-Transparent: assisted](https://img.shields.io/badge/AI--Transparent-assisted-5b6ee1)](AI-TRANSPARENT.md)
```

Or let your git history write the draft for you. From a clone of this repository, point the script at your project:

```bash
python3 scripts/ai_transparent.py draft --repo /path/to/your-project --write
```

The script reads `Assisted-by:` and `Co-Authored-By:` trailers (many AI coding tools already add these), suggests a level, and lists the tools it found. You confirm the result before committing.

---

## Levels

| Level | Meaning |
|---|---|
| `human` | No generative AI used. |
| `assisted` | Humans made it; AI helped (suggestions, editing, review). |
| `co-created` | Humans and AI each made substantial parts; humans directed. |
| `generated` | AI made most of it, directed by humans. |

Plus `review: full | partial | none`, which records whether a human checked the AI's output.

**Every level is equally valid.** The badge is the same color for all of them on purpose.

Badges:

| Level | Markdown |
|---|---|
| human | `![AI-Transparent: human](https://img.shields.io/badge/AI--Transparent-human-5b6ee1)` |
| assisted | `![AI-Transparent: assisted](https://img.shields.io/badge/AI--Transparent-assisted-5b6ee1)` |
| co-created | `![AI-Transparent: co-created](https://img.shields.io/badge/AI--Transparent-co--created-5b6ee1)` |
| generated | `![AI-Transparent: generated](https://img.shields.io/badge/AI--Transparent-generated-5b6ee1)` |

---

## Already using another scheme?

Keep it. AI-Transparent maps onto AI-DECLARATION.md, the AI Usage Scale, and the Linux kernel's `Assisted-by:` trailer ([crosswalk](SPEC.md#8-crosswalk-to-other-schemes)). Add the **Respect** pledge to your project. None of the schemes we reviewed include it.

## Research, papers, and other writing

The pledge works the same way for papers, theses, datasets, and posts. Use one line in your acknowledgments or AI-use statement, next to whatever wording your venue requires:

```
AI-Transparent v0.1 · level: assisted · tools: Claude (language editing) · review: full
```

For reviewers and editors, **Respect** means judging a manuscript on its scholarship. A disclosed AI use that the venue allows is never, by itself, a reason to score it lower. See [SPEC §6.1](SPEC.md#61-research-and-writing) for examples covering papers, theses, datasets, and review reports.

---

## More

- [SPEC.md](SPEC.md): the full specification (one page)
- [templates/](templates/): the file template, PR template, and a CI check
- [ADOPTION.md](ADOPTION.md): how this gets adopted widely
- [AI-TRANSPARENT.md](AI-TRANSPARENT.md): this project's own disclosure

**Status:** v0.1 draft. Feedback welcome via issues.

Spec and docs: [CC0 1.0](LICENSE-DOCS.md) (public domain). Scripts: [MIT](LICENSE).
