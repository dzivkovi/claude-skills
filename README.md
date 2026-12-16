# Claude Skills

Personal [Claude.ai](https://claude.ai) skill library by [Daniel Zivkovic](https://www.linkedin.com/in/magmainc/).

Two kinds of skill live here. Most are **claude.ai capability skills**: a portable `.zip` you upload once to Claude's settings, after which Claude produces the styled output on its own, with no prompting or reminding. Five are **Claude Code workflow skills** that orchestrate your local machine: [read-along](./skills/read-along/) drives your repo, `gh` history, and a real browser to give you a guided tour of work an AI already did, [markdown-to-epub](./skills/markdown-to-epub/) turns Markdown into clickable, listenable EPUBs (via local pandoc) for your Kindle, [markdown-to-pdf](./skills/markdown-to-pdf/) prints Markdown to plain, internal-grade PDFs with clickable links, real tables, and locally rendered Mermaid diagrams, [markdown-to-book](./skills/markdown-to-book/) bundles a folder of markdown chapters into one book in three lockstep editions (an agent-readable .md with provenance frontmatter, an EPUB, a PDF) by orchestrating the two converters above, and [markdown-to-confluence](./skills/markdown-to-confluence/) drafts a Confluence Cloud page from the same Markdown, rendering Mermaid locally so diagrams arrive as pictures instead of as code. Different species, same library. The distinction is spelled out under [Skills in this repo](#skills-in-this-repo) so the workflow skills do not get read as just another document styler. A third kind, **Claude Code plugins**, installs from this repo's marketplace: the first is [gemini](./plugins/gemini/), which asks Google's Gemini for a read-only review or third opinion with the same commands as the Codex plugin.

---

## Why I built this

There is a trust mechanic at work in how high-performing consultants and creators present their work. Call it **borrowed authority**: when your output consistently looks like it came from a credible institution, people unconsciously extend that institution's reputation to you.

I first noticed the pattern watching creators like [Ruben Hassid](https://www.linkedin.com/in/ruben-hassid/) and others in the AI consulting space. Their posts, decks, and documents don't just contain good ideas - they *look* the part. The visual language signals that the author moves in serious circles. It is not deception; it is the same logic behind choosing a well-designed business card over a plain one. The content earns attention, the presentation earns trust.

Anthropic happens to have one of the cleanest brand systems in the AI space: a restrained palette, a warm serif body font, a single coral accent used with discipline. When I produce reports, briefs, and playbooks for clients, I want that visual quality without thinking about it each time. So the first skill I built automates exactly that: every `.docx` Claude generates now looks like it came out of Anthropic's design team.

The result is documents that feel native to the AI world, carry subtle credibility by association, and most importantly - just look good without extra effort.

Two things have changed since then. First, the same brand layer now drives **slides**, not just documents: `branded-pptx` extends Anthropic's base `pptx` skill the way `branded-docx` extends `docx`. Second, I stopped only borrowing other identities and built my own: **Magma**, the house brand of my consultancy [Magma Inc.](https://magmainc.ca) - one typeface (Montserrat), a Bridge Blue navy signature, and a disciplined two-reds-by-surface rule. It is defined once and shared across both Word and slides, so a document and its deck read as one identity.

---

## How Claude skills work

A skill is a folder of instructions, code templates, reference documents, and setup scripts, compressed into a single `.zip` file (with the skill folder at the archive root). When uploaded to Claude:

1. Claude reads the `SKILL.md` file to understand the new capability
2. Trigger phrases in your chat automatically activate the relevant skill
3. Reference files, code templates, and brand tokens are available to Claude throughout the conversation

Skills are installed once under **Settings > Capabilities > Skills** and persist across all future conversations.

---

## Skills in this repo

They fall into two groups: five Claude Code workflow skills that drive your machine, and a set of claude.ai capability skills you upload and forget.

### Claude Code workflow skills

**[read-along](./skills/read-along/)** turns the morning after a long or autonomous coding session into a guided storybook tour. It gathers the merged PRs, issues, and work notes since a scope you name, writes a self-contained HTML storybook that ranks everything most-important-first, then opens a real browser and drives the live product next to the page while you read, one stop at a time, on a strict "say go to turn the page" protocol. It exists because autonomous agents do more than you asked (they find and fix problems along the way), and comprehending that surplus by hand is the real overnight cost.

This is the most developed skill in the library: it was born during an actual tour and hardened through five versions in a single day, across two different projects, each real run turning a failure into the next version's guardrail. It also installs differently from everything below. Because it needs your repo, your `gh` history, and a real browser, you place its folder under Claude Code rather than uploading it to claude.ai. Its [own README](./skills/read-along/) covers the scope modes (own-work, archaeology, divergence), the in-page audio narration, install, and the full evolution story.

**[markdown-to-epub](./skills/markdown-to-epub/)** turns Markdown - a single briefing, or a whole session's worth of research notes - into a clickable, listenable EPUB for the Kindle. It exists because the things worth keeping from a long session are Markdown files that are painful to navigate in a chat UI and impossible to read away from the desk: an EPUB keeps every link live (including timestamped video deep-links that jump to the exact second), reads aloud via text-to-speech, and - when you bundle many files - carries one combined table of contents so a scattered body of knowledge becomes a single book you learn from on the go. Pandoc does the conversion (the one required dependency; a preflight guides its install on any OS); an optional Pillow-drawn cover gives it a real branded spine in the library, dated so successive same-month versions stay distinct. It ships the Magma identity as the default cover and rebrands by swapping one square logo and a couple of colors. Like read-along it drives your local machine, so it lives under Claude Code rather than uploading to claude.ai; unlike read-along, its SKILL.md is self-sufficient, so it needs no separate README.

**[markdown-to-pdf](./skills/markdown-to-pdf/)** prints Markdown as a plain, internal-grade PDF - the working-document sibling of the branded skills, and of markdown-to-epub above (EPUB is the reading format, this is the printing one). It exists because the two obvious conversion routes each fail half the job: browser print pipelines render beautiful tables and Mermaid diagrams but emit PDFs whose links are all dead text (measured: zero /URI annotations out of headless Chrome, and no flag fixes it), while lightweight PDF writers keep links alive but print tables as raw pipe characters. Its single reportlab engine does both halves: every hyperlink stays clickable (including timestamped video deep-links, even inside table cells), pipe tables become real grids with shaded headers, ```mermaid fences render locally via mermaid-cli (no network, no kroki dependency), and every page carries light stamps chosen by audience: Page N of M and the date always, plus - depending on `--stamp-preset` - the source filename in the footer when you are printing your own research (so a page that falls out of the stack still names the markdown it came from), or your contact line when the PDF is going to someone else. Positions stay fixed on purpose: the preset chooses what is stamped, never where. Deliberately no cover page, no TOC, no brand tokens: that restraint is what lets the output read as an internal working document rather than a consulting artifact. Its SKILL.md is self-sufficient.

**[markdown-to-book](./skills/markdown-to-book/)** bundles a folder of markdown chapters into one book published in three lockstep editions sharing one basename: a single-file `.md` agent edition, plus the `.epub` reading edition and `.pdf` print edition via the two sibling skills above. It exists because a multi-file knowledge folder has three readers with different needs - you on a Kindle, you at a printer, and increasingly an AI agent that wants the whole corpus as ONE file it can take as context. The agent edition opens with a small provenance frontmatter header (origin repo@commit, the exact source files in order, a one-line purpose), so a receiving agent knows what it holds, where it came from, and whether it might be stale - an agent-to-agent handoff contract kept deliberately smaller than any protocol. The bundler is one stdlib-only script (ordered concatenation, link hygiene for standalone reading, the provenance header); conversion stays owned by markdown-to-epub and markdown-to-pdf - this skill is the orchestrator whose real job is keeping the three editions from silently drifting apart. Its SKILL.md is self-sufficient.

**[markdown-to-confluence](./skills/markdown-to-confluence/)** drafts a Confluence Cloud page from a Markdown file, and is the wiki-page sibling of the print and e-reader converters above. It exists because of one specific defeat: paste a document containing ```mermaid fences into Confluence and every diagram arrives as a code block showing its own source. The reader gets the recipe instead of the picture. This skill renders those fences locally with mermaid-cli first, exactly as markdown-to-pdf does, so what lands on the page is a diagram.

The bigger surprise was what turned out to be unnecessary. The obvious build is a pandoc pipeline into Confluence's HTML, which then needs a long list of attributes stripped because Confluence's validator rejects what pandoc emits. That whole layer can be deleted: the Atlassian MCP accepts raw Markdown and converts headings, pipe tables, fenced code, lists, blockquotes, links, and images to native Confluence storage format on its own, correctly. So the skill sends Markdown, and the only preprocessing that earns its place is the diagrams plus lifting the leading H1 out, because the page title is a separate argument.

The one real tradeoff is what to do with a rendered diagram, and the skill makes it an explicit choice rather than a default you discover later. Inlined as a base64 data URI, a diagram needs no attachments and no API token, but the body grows by roughly 1.35x the image bytes and every one of those bytes crosses the tool call: a three-diagram architecture document measured 128 KB inline against 9 KB with placeholders, where each diagram becomes a one-line marker you drag the rendered PNG onto. The PNGs are written to disk either way, so the manual path is always available as a fallback. Two limits are worth knowing before you meet them: the Atlassian MCP has no attachment scope at all, which is why placeholders is a first-class mode rather than a workaround, and a draft cannot be flipped to published by updating it. This skill targets Confluence Cloud only. Self-hosted Data Center speaks a different API, so the working pattern there is to draft on Cloud and paste the body into the destination in edit mode, which carries text, tables, and images across in one go.

**It has a hard dependency the others do not: the Atlassian MCP server, connected and authenticated for your site.** There is no REST fallback, and an agent cannot complete the OAuth flow on your behalf, so authorize it in an interactive session first or the skill cannot do anything at all. mermaid-cli is needed only when the document actually contains diagrams. Its SKILL.md is self-sufficient.

### Claude Code plugins

Plugins live under [plugins/](./plugins/) and install from this repo's marketplace instead of a `.zip`:

```text
/plugin marketplace add dzivkovi/claude-skills
/plugin install gemini@dzivkovi
```

**[gemini](./plugins/gemini/)** adds Google's Gemini as a third expert beside Claude and Codex, with the same command shape as the OpenAI Codex plugin: `/gemini:review` for a review of the current diff, `/gemini:rescue` for one read-only question, and `/gemini:setup` for a readiness check. "Ask Gemini" and "ask Codex" then route the same way, and "ask both" runs them in parallel. It is three skills and one standard-library Python script calling the Gemini REST API. Claude decides what Gemini sees: a brief it writes, plus, with `--repo`, repository files it names, each of which git has to list as shareable before it is attached (tracked or untracked-not-ignored, not matched by `git check-ignore`, not a secret file name or a link); one refused file and nothing is sent. That design came out of three review rounds that kept finding leaks in the Gemini CLI's own `.gitignore` filtering, so Gemini no longer explores the repository by itself. The [plugin README](./plugins/gemini/) has the rules, the canary results and how this compares with the Codex plugin. Needs Python 3.10+, git and a `GEMINI_API_KEY`.

**Ask Your Binder skills** live in their own repository, [ask-your-binder-skills](https://github.com/dzivkovi/ask-your-binder-skills): a systems-thinking skill for working through a hard problem with proven methods (it works with no account), and skills that get cited answers from a book or from your own documents.

### claude.ai capability skills

Upload the `.zip` under Settings, then Claude produces the styled output on its own.

| Skill | What it does | Trigger phrases |
|-------|-------------|-----------------|
| [branded-docx](./skills/branded-docx/) | Generates Word documents with pluggable brand themes. Ships with five brands (see below). Add new brands by creating one `.md` file. | `branded report`, `coral docx`, `jasminahomes style`, `accessible`, `large print`, `my branding`, `professional Word doc` |
| [branded-pptx](./skills/branded-pptx/) | Generates PowerPoint decks with the same pluggable brand themes, as a brand layer on top of Anthropic's base `pptx` skill. Distils prose onto slides and pushes full wording into speaker notes. Ships the **Magma** brand today. v0.2.0 adds a font preflight (install the brand font as static cuts, or decks render rough) and a render-and-fix QA pass so output comes out sharp, not first-draft. | `branded deck`, `magma deck`, `coral slides`, `turn this into slides`, `my brand deck`, `polished deck` |
| [slop-check](./skills/slop-check/) | Fresh-eyes logic-and-slop review of prose. Catches writing that reads like fine English but is logically, mathematically, or definitionally wrong, plus internal contradictions, drift off the piece's own point, and AI tells. NOT a fact-checker - a logic gate to run after the facts are verified, before publishing. One reviewer per file, fans out for many. Report-only, never edits. Brand-neutral: reads each project's own `CLAUDE.md` for its house style. | `slop check`, `logic and slop review`, `check this for AI slop`, `fresh-eyes review`, `catch contradictions and AI tells`, `review my copy before publishing` |

### Available brands

| Brand | File | Identity | Typography | Use case |
|-------|------|----------|------------|----------|
| **Magma** | [docx](./skills/branded-docx/brands/magma.md) / [pptx](./skills/branded-pptx/brands/magma.md) | My own house brand from [magmainc.ca](https://magmainc.ca) - Bridge Blue navy signature, two reds chosen by surface, cool near-white tones | Montserrat (one typeface, hierarchy by weight) | My consultancy's own documents and decks, as one identity |
| **Coral** | [coral.md](./skills/branded-docx/brands/coral.md) | Anthropic visual identity - warm red accent, off-white tone | Poppins + Georgia | Client reports, tech briefs, polished deliverables |
| **RE/MAX** | [remax.md](./skills/branded-docx/brands/remax.md) | RE/MAX Bridge palette - deep navy, bridge red, warm neutrals | Metropolis + Arial | Real estate branded documents |
| **Jasmina Homes** | [jasminahomes.md](./skills/branded-docx/brands/jasminahomes.md) | PropTech Luxury hybrid - RE/MAX colors on Coral's dense, modern layout | Poppins + Georgia | Real estate documents with tech-forward feel |
| **Accessible** | [accessible.md](./skills/branded-docx/brands/accessible.md) | High-readability theme for glasses wearers - WCAG-grounded contrast, deep blue accent that prints crisp, brand-neutral | Arial + Verdana (both built-in) | Printed documents for adult readers with reading glasses (presbyopia) - not a low-vision theme |

A brand is just a Markdown file of tokens, so the same identity can drive both skills. **Magma** ships for both Word (`branded-docx`) and slides (`branded-pptx`) today; the other four are document themes. More brands and skills will be added as the need arises.

---

## Repo structure

```
claude-skills/
  skills/
    branded-docx/                     # Skill: branded Word documents
      SKILL.md                          # Brand-agnostic engine
      brands/
        magma.md                        # Magma Inc. house identity (magmainc.ca)
        coral.md                        # Anthropic visual identity theme
        remax.md                        # RE/MAX Bridge palette theme
        jasminahomes.md                 # PropTech Luxury hybrid theme
        accessible.md                   # High-readability theme for glasses wearers
        coral-logo.png                  # Coral logo
        remax-logo.png                  # RE/MAX logo (400x245px)
        magma-logo.png                  # Magma logo
    branded-pptx/                     # Skill: branded PowerPoint decks
      SKILL.md                          # Brand-agnostic deck engine (extends base pptx)
      brands/
        magma.md                        # Magma Inc. identity for slides
        magma-logo-dark.png             # Logo lockup for navy bookend slides
        magma-logo-white.png            # Logo lockup for light slides
        magma-logo-black.png            # Mono logo variant
    read-along/                       # Skill: guided storybook tour of accumulated work (Claude Code)
      SKILL.md                          # The tour engine: gather, storybook, browser, stop-and-go protocol
      audio-player.md                   # Reference doc: the in-page Web Speech narration widget + research
      README.md                         # What it is, scope modes, install, the five-versions-in-a-day story
    slop-check/                       # Skill: fresh-eyes logic-and-slop review of prose
      SKILL.md                          # Standalone reviewer; reads each project's own house style
    markdown-to-confluence/           # Skill: draft a Confluence Cloud page from Markdown (Claude Code)
      SKILL.md                          # MCP publish procedure, image-mode tradeoff, Cloud-only limits
      scripts/
        prepare_confluence_markdown.py  # Renders mermaid to PNG, lifts the H1 out as the page title
  releases/
    branded-docx.zip                  # Ready-to-upload build (folder at zip root)
    branded-pptx.zip                  # Ready-to-upload build (folder at zip root)
  scripts/
    build-skills.sh                     # Packages skills/ into releases/
  README.md
```

Each skill follows the same folder convention:
- `SKILL.md` - what Claude reads at runtime (the brain)
- `brands/` - pluggable theme files (one per brand identity)

---

## Installing a skill

For the claude.ai capability skills (`branded-docx`, `branded-pptx`, `slop-check`), no coding is required - this is a two-minute upload:

1. Download the `.zip` file from the [Releases](../../releases) page (or the [`releases/`](./releases/) folder)
2. In [claude.ai](https://claude.ai), open **Settings** and find **Skills** (listed under Capabilities, or Customize, depending on your plan)
3. Click **Create skill** (the **+**) and select the `.zip`
4. Done - the skill is active in all future conversations

That is the whole process for most people. The developer requirements below only matter if you run the skills locally in Claude Code rather than on claude.ai.

### Installing read-along (Claude Code, not an upload)

`read-along` is a workflow skill, so it goes where your repos and browser live rather than into claude.ai Settings. Unzip [`releases/read-along.zip`](./releases/) (or copy the `skills/read-along/` folder) into either location:

- `~/.claude/skills/read-along/` - available in every project
- `<your repo>/.claude/skills/read-along/` - that project only

Then open a Claude Code session on the repo you want toured and say `/read-along`. It works best with `gh` authenticated and a browser MCP wired to a CDP-enabled Chrome; without the browser it falls back to narrate-only mode and you click under its direction. Full details are in its [README](./skills/read-along/).

### First-time setup (local / Claude Code only)

On claude.ai you do not install anything: Claude provisions Node, the generation libraries, and font fallbacks inside its own sandbox each session. If instead you run a skill **locally under Claude Code**, install the runtime it calls: `branded-docx` needs Node.js + `npm install -g docx`; `branded-pptx` needs Node.js + `npm install -g pptxgenjs`, plus LibreOffice (`soffice`) and Poppler (`pdftoppm`) for its slide-render QA loop, and Anthropic's base `pptx` skill (the only place the marketplace step applies: `/plugin marketplace add anthropics/skills`). Each brand file lists its own font requirements:

| Brand | Fonts needed |
|-------|-------------|
| Magma | Montserrat ([Google Fonts](https://fonts.google.com/specimen/Montserrat)) - install static Regular + Bold cuts, not only the variable font |
| Coral | Poppins ([Google Fonts](https://fonts.google.com/specimen/Poppins)) + Georgia (built-in) |
| RE/MAX | Metropolis ([GitHub](https://github.com/chrismsimpson/Metropolis)) + Arial (built-in) |
| Jasmina Homes | Poppins ([Google Fonts](https://fonts.google.com/specimen/Poppins)) + Georgia (built-in) |
| Accessible | Arial (built-in) + Verdana (built-in) - no install required |

---

## Utility scripts

[`scripts/`](./scripts/) holds tooling that isn't itself a skill - `build-skills.sh` (packages `skills/` into `releases/`), `check-skill-links.sh` (catches skills that have drifted out of version control), and `chrome-cdp.sh` (starts/checks/kills a Chrome instance for CDP browser automation, and verifies it's actually yours before trusting it). If you're using any browser-driving skill or tool in this repo, [`scripts/README.md`](./scripts/README.md) is worth reading first - it also untangles the four different things confusingly named "chrome" + "cdp" across this ecosystem.

---

## Sharing skills

The `.zip` file is self-contained. Share it exactly as you would share any file - email, Dropbox, USB, or just point people at the [Releases](../../releases) page. The recipient uploads it to their own Claude settings. No accounts, no marketplace, no dependency on this repo.

---

## Why I evaluate my skills (and you should too)

Your skill's `description` field tells Claude when to use it. Evals are how you check whether that instruction is actually working — whether Claude picks up your skill when a real user asks for what it does. Without evals, a skill that works perfectly on your desk can silently fail in the wild because the description doesn't match how people really phrase things.

### The two kinds

- **Trigger evals** — does Claude fire the skill when a user asks? Tests *description quality*.
- **Behaviour evals** — when it fires, does the output come out right? Tests *instruction quality*.

### Start here in 5 minutes

1. Open [`branded-docx-workspace/trigger-eval.json`](./branded-docx-workspace/trigger-eval.json) — 20 real-world queries, 10 that should trigger this skill, 10 that shouldn't. Skim them: that's what a basic trigger-eval set looks like.
2. Open [`eval_review.html`](./branded-docx-workspace/eval_review.html) in a browser — click through, toggle `should_trigger`, add your own queries, export an updated set.
3. When you're ready to do this for *your own* skill, install Anthropic's [`/skill-creator`](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/skill-creator/skills/skill-creator/SKILL.md) plugin, open a Claude Code session in your skill's folder, and say something like *"use skill-creator to run trigger evals against my skill."* It generates the queries, runs them against Claude, and reports trigger accuracy.

You don't need to understand the jargon yet — reading the JSON file teaches you what good queries look like, and running the loop once teaches you the rest.

### What running it on this skill taught me

I ran the full loop against v2.5.0 and got 6/12 on training queries and 4/8 on held-back test queries — stable across all 5 iterations. (The split is skill-creator's way of checking whether a description overfits to the exact queries it's tuned on: 60% used to guide improvements, 40% held back to score honestly.) That score *looked* like "the description is already optimal." It wasn't. Every one of the 10 positive queries had `trigger_rate = 0.0` — the skill never fired, across 3 attempts each — and every negative query passed trivially by also not firing. **The whole score was a clean pass-by-default.** Three lessons stuck:

- **Never trust the headline score alone — read per-query `trigger_rate`.** A description that never fires gets a free 50% on a balanced eval.
- **The `description` field has a hard 1024-character upload cap.** Mine was 1192 chars after v2.5.0; uploads silently rejected it with *"field 'description' in SKILL.md must be at most 1024 characters."* I trimmed it to 964 (same coverage, less synonym redundancy) and rebuilt.
- **On Windows, prefix `run_loop` with `PYTHONUTF8=1 PYTHONIOENCODING=utf-8`** — the default `cp1252` codec crashes when the live HTML report writes a `✗` character.

### The state of this eval suite

| Check | Status |
|---|---|
| Description fits 1024-char upload cap | ✅ 964 / 1024 |
| Trigger-eval loop runs end-to-end | ✅ 20 queries × 5 iterations |
| Negative queries correctly don't trigger | ✅ 10 / 10 |
| Skill fires on natural-language queries | ⚠️ 0 / 10 under the automated test — but that test only checks one of several ways a skill can fire; an independent sanity check is still pending (see workspace README) |
| Behaviour evals (does the .docx come out right?) | ⬜ Not started |

Honest verdict: the suite has **real coverage on triggering but no coverage on output quality**. The 0 / 10 result is ambiguous — the tool tests one specific invocation path, not all of them. Open questions and next-cycle tasks live in [`branded-docx-workspace/README.md`](./branded-docx-workspace/).

### Deep dive

- [`/skill-creator` docs](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/skill-creator/skills/skill-creator/SKILL.md) — the framework that runs the loop
- [Agent Skills best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices.md) — Anthropic's guidance on writing descriptions that route well

---

## Licence

MIT. Use freely, adapt as needed, attribution appreciated but not required.
