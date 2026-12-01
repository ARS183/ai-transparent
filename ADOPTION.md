# Adoption playbook

Goal: AI-Transparent becomes the default way projects talk about AI use, the
way the Contributor Covenant became the default code of conduct.

## The positioning (the one thing to get right)

The space is crowded. As of December 2026 there are at least six distinct
AI-disclosure schemes for repositories, and none has broad adoption:

- [AI-DECLARATION.md](https://github.com/DimwitLabs/AI-DECLARATION.md) (formerly CANDOR.md): six levels; about 62 GitHub stars
- [AI Usage Scale](https://github.com/karauda/ai-usage-scale): levels 0–5; about 3 stars
- [AIUSE.md](https://github.com/aiusemd/spec): no levels, attaches chat logs; 0 stars
- [aidecl](https://ai-declaration.github.io/): YAML file + CLI; git-history estimation "planned"
- [ai-level.dev](https://ai-level.dev/), [AI Transparency Act badges](https://github.com/Vibrantic/Ai-Transparancy-Act): badge-only schemes

A 2026 study of open-source AI policies found no shared convention yet
([arXiv 2609.07542](https://arxiv.org/html/2609.07542)).

**Don't compete as "a better level scale".** That race has no winner. Compete on
a **reader-side pledge (Respect)** and **evidence from git history**.

Checked December 2026: AI-DECLARATION.md, the AI Usage Scale, AIUSE.md, and
aidecl have **no reader-side no-penalty clause and no working git-trailer
tooling**. aidecl lists git-history estimation as "planned", so ship the tooling
early (Phase 4, step 10). The badge-only schemes were not checked in detail, so
say "none of the schemes we checked", never "the only one".

**Prior art to credit:** the AI Usage Scale's original [manifesto](https://github.com/karauda/ai-usage-scale/blob/main/docs/history/manifesto-2026-07.md)
(July 2026; retired from their homepage in v1.3.0 on 2026-10-11 and kept in
their archive) made the same diagnosis we do: people who disclose AI use get
penalized, so silence wins ("There is no shameful level. There is only an
undeclared one."). Its answer is a scale whose levels don't rank each other,
and it asks only creators to act ("Declare your level"). AI-Transparent's
addition is the reader-side commitment. Always credit the manifesto when
making the "not a shame" argument.

Treat every other scheme as a partner: "keep your scale, add our pledge."

**Decision (2026-12-01): AI-Transparent stays an independent pledge.** It keeps
its own name, four levels, and site, works alongside the other schemes, and
credits their prior work. It does not merge into another scheme.

Pitch in one sentence:

> People hide AI use because disclosing it gets them punished. AI-Transparent
> is the pledge that makes disclosure safe.

## Why this can spread

| What made the Contributor Covenant spread | How AI-Transparent copies it |
|---|---|
| One page, copy-paste ready | One template file, 60-second adoption |
| A values statement, not a legal contract | Not a license; no legal review needed |
| GitHub offered it as a one-click option | Target: GitHub "community files" and tool makers (step 5) |
| Big projects adopted it early | Seed repos and partner schemes (steps 3–4) |

## Launch plan

Times are estimates for one person working part-time.

### Phase 1: Ready to show (1–2 days)

1. **Claim the name** (30 min). Name decided: **AI-Transparent**. The GitHub
   org name `ai-transparent` is taken by an unrelated, inactive org, so the
   repo lives at `ARS183/ai-transparent` for now (a later transfer to an org
   keeps redirects). Still to do: register a domain (`ai-transparent.org` or
   `.dev`) and the PyPI name `ai-transparent` before announcing anything.
2. **Publish the repo.** Done: private repo created, template links to the
   real spec, author set in `LICENSE`, full CC0 text in `LICENSE-DOCS.md`,
   and the repo is public (so seed repos' links to the spec work).
3. **Review everything.** Done (`review: full`).
4. **One-page website** (half a day). Placeholder live at
   https://ai-transparent.pages.dev (Cloudflare Pages, direct upload of
   `site/`). At launch, replace it with the full page (slogan, two-sided
   pledge, badge, copy button). To update it, upload `site/` again as a new
   deployment of the `ai-transparent` project, or connect the repo to Pages
   for automatic deploys.

### Phase 2: Seed (2–4 weeks)

5. **10 seed repos before launch.** Your own projects, then colleagues' and
   friends'. A launch post that says "already used by 10 projects" lands much
   better than one with no users.
6. **Contact the partner schemes.** Open a friendly issue on AI-DECLARATION.md
   and the AI Usage Scale: "We built a crosswalk to your levels. Would you
   consider adding a Respect clause? Happy to link to you." Two allies are
   worth more than two rivals.
7. **Write the essay.** Title idea: *"Stop punishing people for telling the
   truth about AI."* It must credit the AI Usage Scale manifesto and the
   disclosure-paradox study it cites, since both made this argument first.
   The essay's own contribution is the reader-side half: what reviewers and
   readers commit to. Use real examples: the Linux kernel debate over
   `Assisted-by` trailers ([kernel policy](https://docs.kernel.org/process/coding-assistants.html),
   [July 2026 RFC thread](https://lkml.iu.edu/2607.0/03178.html)), and projects
   reported to forbid AI-credit trailers (verify each example against the
   project's own policy page before citing it).
   The essay is the launch, not the spec.

### Phase 3: Launch (1 week)

8. **Post in one wave:** Hacker News (Show HN), Lobsters, r/programming,
   dev.to, Mastodon/Bluesky. Lead with the essay and link the spec.
9. **Answer every comment for 48 hours.** Take criticism into v0.2 publicly.
   "Changed after feedback from @x" builds trust fast.

### Phase 4: Distribution (ongoing; this decides whether it becomes the default)

10. **Make the tooling one line.** Publish the script to PyPI
    (`pipx run ai-transparent draft`) and as a reusable GitHub Action, so
    adopters don't need to copy the script (1–2 days).
11. **AI tool makers** are the biggest lever. Several AI coding tools already
    add `Co-Authored-By:` trailers. Propose a feature to each: "offer to create
    or update AI-TRANSPARENT.md". One major tool shipping this beats any amount
    of marketing.
12. **Platforms.** Propose AI-TRANSPARENT.md as a recognized community-health
    file (next to CODE_OF_CONDUCT.md and SECURITY.md) through GitHub's
    public feedback channels. This is a long shot, but it is how the Contributor
    Covenant became the default.
13. **Academia.** Journals already require AI disclosure. Offer the one-line
    statement as a ready-made format for acknowledgments sections. Your own
    papers can be the first examples.
14. **Regulation.** EU AI Act transparency obligations (Article 50) and
    California's AI Transparency Act are raising interest in disclosure. A
    voluntary, human-readable standard is useful context for companies, but
    don't claim AI-Transparent provides legal compliance.

## Measure it

- Count repos containing `AI-TRANSPARENT.md` with GitHub code search, monthly.
- Targets: **10** repos at launch, **100** in 3 months, **1,000** in a year.
  Under 50 after 3 months is the signal to rethink the positioning.

## Risks and answers

| Risk | Answer |
|---|---|
| "Another standard" fatigue (the xkcd 927 problem) | Lead with the crosswalk: we extend other schemes, we don't replace them. |
| Honor system; people under-declare | The git-trailer check catches obvious mismatches. The Respect pledge removes the motive to hide. |
| Anti-AI projects reject it | They can adopt it too: Respect allows stated limits on AI use. It only forbids punishing honesty. |
| Pro-AI hype ("AI-washing") | Levels are neutral and the `review` field keeps accountability visible. |
| Confusion with a license | Say "not a license" everywhere; always write `License: MIT · AI-Transparent`. |

## Versioning and governance

- Collect feedback through GitHub issues during `0.x`.
- Freeze **v1.0** after about 3 months of public feedback and at least 50 adopters.
- After 1.0, keep the four levels and three review values stable forever, so
  existing declarations never break.
