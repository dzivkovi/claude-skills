# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Repo Is

A personal library of portable skill `.zip` files for Claude.ai. Each skill is a ZIP archive (the skill folder at the archive root) containing instructions (`SKILL.md`), reference docs, setup scripts, and sample assets. Users upload the `.zip` under Claude.ai Settings > Skills to permanently extend Claude's behavior. (claude.ai requires a `.zip`, not the older `.skill` extension.)

## Build Commands

```bash
# Build all skills into releases/
./scripts/build-skills.sh

# Build a single skill by name
./scripts/build-skills.sh branded-docx
```

The build script zips each skill folder that contains a `SKILL.md` and outputs `releases/<skill-name>.zip` (skill folder at the archive root, as claude.ai requires).

## Releasing a skill (independent versioning - do all four steps)

This is an **independent-versioning monorepo**: each skill is its own independently-versioned, independently-released package, with its own SemVer and its own release line. Releasing ONE skill never touches the others' versions or releases. When you finish or update a skill, do all four steps - **skipping step 4 is the easy mistake** (the zip lands in `releases/` but nothing appears on the GitHub Releases page the README sends people to):

1. **Bump its SemVer** in `skills/<skill>/SKILL.md` `metadata.version` (MAJOR = breaking, MINOR = new capability, PATCH = fix).
2. **Build the zip:** `./scripts/build-skills.sh <skill>` -> `releases/<skill>.zip`.
3. **Commit** the source change + the rebuilt `releases/<skill>.zip` (+ any README/table rows).
4. **Cut the GitHub Release** (the canonical, browsable, immutable artifact people actually download):

   ```bash
   gh release create <skill>-v<version> releases/<skill>.zip \
     --title "<skill> v<version>" \
     --notes "what changed"
   ```

**Tag convention: `<skill>-v<version>`** (e.g. `slop-check-v0.1.0`, `branded-pptx-v0.2.0`). The per-skill prefix is what lets one repo carry many independent release lines - it is the mechanism, not decoration. The `releases/` folder is a convenience mirror of the latest zips; the tagged GitHub Release is the versioned distribution.

**When a release adds or removes a skill, also refresh the GitHub About description** (`gh repo edit --description "..."`, 350-char cap). It is the one piece of repo prose with no build step and no reviewer, so it silently goes stale: it named only branded-docx/branded-pptx/slop-check for weeks after read-along and markdown-to-epub shipped. Patch releases of an existing skill do not need it; roster changes do. Leave the repo topics alone - they carry the search discoverability, which is also why the repo keeps its generic `claude-skills` name.

Worked example (slop-check, 2026-06-28): `0.1.0` in SKILL.md -> `build-skills.sh slop-check` -> commit `releases/slop-check.zip` -> `gh release create slop-check-v0.1.0 releases/slop-check.zip`. The first publish did steps 1-3 but missed step 4, so the Releases page stayed empty until the tag was cut. That gap is why this checklist exists.

## Cross-skill dependencies

`markdown-to-book` calls into `markdown-to-epub` (make_cover.py, epub.css, pandoc recipe) and `markdown-to-pdf` (print_markdown.py flags). The dependency is on those skills' **script interfaces**, not their internals. Before releasing a change to either converter, `rg` the changed script/flag name across `skills/` for consumers; a breaking interface change is a MAJOR bump for the converter AND requires updating and re-releasing `markdown-to-book` in the same cycle. Internal changes (rendering quality, styling) need nothing. The same rule applies to any future skill that layers on another (branded-docx/branded-pptx layer on Anthropic's base skills the same way, but those live outside this repo, so the risk there is upstream drift, not our releases).

## Skill Folder Convention

Every skill under `skills/<skill-name>/` follows this structure:

| Path | Purpose |
|------|---------|
| `SKILL.md` | Runtime instructions Claude reads (required YAML frontmatter: `name`, `description`; optional: `metadata`, `license`, `compatibility`) |
| `references/` | Human-readable docs Claude consults (brand systems, setup guides) |
| `scripts/setup/` | One-time setup automation (font installers, env checks) |
| `assets/` | Sample outputs and templates for previewing |

## Current Skills

- **branded-docx** — Generates `.docx` files styled with pluggable brand themes. Ships with five brands: **coral** (Anthropic visual identity: Poppins + Georgia, warm red accent), **remax** (RE/MAX Bridge palette: Metropolis + Arial, navy/red), **jasminahomes** (PropTech Luxury hybrid: RE/MAX colors on Coral's dense layout, Poppins + Georgia), **accessible** (high-readability theme for glasses wearers: Arial + Verdana, deep blue palette, brand-neutral - calibrated for presbyopia, not low vision), and **magma** (Magma Inc. house identity from magmainc.ca: Montserrat as the single typeface with hierarchy by weight, Bridge Blue navy signature, two-reds-chosen-by-surface rule). Add new brands by creating a single `.md` file in `brands/`. Extends the base `docx` skill.
- **branded-pptx** — Generates `.pptx` decks with the same pluggable-brand model, layered on Anthropic's base `pptx` skill. Distils prose onto slide faces and pushes full wording into speaker notes via `addNotes()`. Ships the **magma** brand today (shares Magma's palette with branded-docx so a deck and its document read as one identity; each skill keeps its own `brands/` copy). Currently version 0.2.0, which front-loads a **Preflight** (install the brand font as static Regular/Bold cuts: a bare variable font renders as "Thin" and makes the QA preview lie) and reframes slide QA as a **Definition of Done** (render every slide, fix the one or two overflow defects, declare done only after a clean render). v0.2.0 was the fix for "the same skill produced a rough deck on one machine and a sharp one on another" - the difference was environment, not the templates.
- **slop-check** — Fresh-eyes logic-and-slop review of prose: catches writing that reads like fine English but is logically, mathematically, or definitionally wrong, plus internal contradictions, drift off the piece's own stated point, and AI tells. NOT a fact-checker - a logic gate to run after the facts are verified, before publishing. One reviewer per file (fans out for many), report-only (never edits). Brand-neutral: reads each project's own `CLAUDE.md`/`AGENTS.md` for house style, so it travels unchanged. Standalone (no base skill). Currently version 0.1.0.
- **markdown-to-book** — Bundles an ordered collection of markdown files into one book in three lockstep editions sharing one basename: a single-file `.md` agent edition with provenance frontmatter (origin repo@commit, source list, one-line purpose - the context handoff for another AI agent), an `.epub` via markdown-to-epub, and a `.pdf` via markdown-to-pdf. One stdlib-only script (`scripts/bundle.py`) does the deterministic bundling; the sibling skills own conversion. Encodes the lockstep rule (a chapter edit invalidates all three editions) and Mermaid render validation. A Claude Code workflow skill like read-along; SKILL.md is self-sufficient. Currently version 0.1.0.
- **read-along** — Guided storybook walkthrough of accumulated work (a session, a PR batch, an overnight run): gathers merged PRs/issues/`work/` notes in scope, writes a self-contained ranked HTML storybook, drives the live product in a real CDP browser next to it, and runs a strict stop-and-go ("say go") protocol with a final decisions list. This is the repo's only **Claude Code workflow skill**, not a claude.ai upload: it needs a git repo, `gh`, subagents, and a browser MCP, none of which exist in the claude.ai sandbox, so it installs by dropping the folder under `~/.claude/skills/` (or a project `.claude/skills/`). Two folder-convention exceptions, both deliberate: (1) its reference doc `audio-player.md` sits BESIDE `SKILL.md` at the folder root, not under `references/`, because `SKILL.md` reads it "beside this file"; (2) its `SKILL.md` carries no `metadata.version` frontmatter (version 5 is stated in the body) and was published byte-for-byte from the author's working copy, so the release-process step 1 (bump `metadata.version`) does not apply as written - tag the GitHub Release from the body version instead. The intermediate v1-v4 development files are intentionally not shipped.
- **markdown-to-epub** — Converts Markdown (one file or a bundled book of many) into clickable, listenable EPUBs for Kindle via local pandoc, with an optional Pillow-drawn branded cover carrying a date stamp. A Claude Code workflow skill like read-along; SKILL.md is self-sufficient. The conversion itself is deliberately scriptless (native pandoc); the only code files are the pandoc preflight and the cover generator.
- **markdown-to-pdf** — Prints Markdown to a plain, internal-grade PDF: clickable links everywhere (including inside table cells and timestamped video deep-links), real tables, ```mermaid fences rendered locally via mermaid-cli, and light header/footer stamps chosen by an audience preset (`--stamp-preset research|client|minimal`): Page N of M and the date always, plus the source filename in the footer when printing your own research or your contact line when sending a deliverable. Positions are fixed by design - a preset picks what is stamped, never where, because Anthropic's own best-practices doc names "offering too many options" an anti-pattern and prescribes a default with an escape hatch. One reportlab engine in `scripts/print_markdown.py` (PEP 723 header, `uv run` resolves deps). Converged from two earlier converters after headless Chrome's print path was measured to emit zero /URI link annotations (issue #4). Deliberately no cover/TOC/brand tokens - that is branded-docx territory. A Claude Code workflow skill; `assets/sample.md` is the install smoke test.

## Claude Code plugins (`plugins/`)

A third kind of artifact, beside claude.ai skill zips and Claude Code workflow skills. A plugin is what gives commands a `<plugin>:` prefix (`/gemini:rescue`); a plain skill only gives `/gemini-rescue`. The repo root carries `.claude-plugin/marketplace.json` (marketplace name `dzivkovi`), which lists each plugin under `plugins/<name>/`. Install: `/plugin marketplace add dzivkovi/claude-skills`, then `/plugin install <name>@dzivkovi`.

- **No zip, no `build-skills.sh`.** The marketplace serves the folder straight from git, so a merge to `main` is the release. The version lives in `plugins/<name>/.claude-plugin/plugin.json` and in that plugin's entry in `marketplace.json`; bump both together. A GitHub Release is optional (tag `<plugin>-v<version>`, no asset), and roster changes still need the About description refresh.
- **Skills inside a plugin** sit at `plugins/<name>/skills/<skill>/SKILL.md`; the folder name becomes the command (`skills/rescue` -> `/gemini:rescue`). They reach the plugin's own files through `${CLAUDE_PLUGIN_ROOT}`.
- **Check before merge:** `claude plugin validate .` (marketplace) and `claude plugin validate plugins/<name>`; then install into a throwaway profile (`CLAUDE_CONFIG_DIR=$(mktemp -d)`, `claude plugin marketplace add <path>`, `claude plugin install <name>@dzivkovi`). A fresh profile is not logged in, so a real slash-command dispatch runs with your normal profile and `claude -p "/<name>:<skill>" --plugin-dir plugins/<name>`.

Current plugins:

- **gemini** (v0.2.0, default model `neon`) - Google's Gemini as a third expert with the Codex plugin's command shape: `/gemini:review`, `/gemini:rescue`, `/gemini:setup`. One stdlib script, `plugins/gemini/scripts/gemini_review.py`, calling the REST API: file mode sends Claude's brief; `--repo <paths>` also attaches repository files that pass a git gate (`ls-files`, `check-ignore --no-index`, `check-attr filter`, `ls-files -v`, a secret-name list, an lstat link check that also sees NTFS junctions). Tests: `python -m pytest plugins/gemini/tests -q`. The gate is load-bearing: never replace a git call with a parser of our own, keep "one refused explicit file aborts the whole request", and rerun the `--dry-run` canary from the plugin README after any change to it. Agent mode (the Gemini CLI exploring the repo) was removed on 2026-11-12 after three review rounds found leaks in the CLI's own filtering; it is parked in #14.

## Key Architectural Notes

- Skills are self-contained in *packaging*, not in *capability*: each folder zips into a standalone `.zip` that carries everything it defines (SKILL.md, brand files, logos), but the Skills format has no dependency manifest - there is no `requires:` field, so a skill cannot declare or auto-install another skill. `branded-docx` and `branded-pptx` are deliberately thin brand layers that expect the base `docx`/`pptx` skill to be installed separately; if a base skill is absent they still load and trigger, but Claude falls back on general knowledge instead of the base skill's codified rules.
- `SKILL.md` is the entry point Claude reads at runtime - its `description` field controls trigger-phrase matching.
- `branded-docx` layers on the base `docx` skill and `branded-pptx` on the base `pptx` skill (neither base lives in this repo) for the technical generation rules. Brand themes live in each skill's `brands/*.md` - one file per brand. Runtime libraries (`docx`, `pptxgenjs`) and the slide-QA binaries (LibreOffice, Poppler) are not bundled either; each SKILL.md's Setup section carries the install commands, which Claude runs in whatever sandbox executes the skill (an ephemeral Linux container on claude.ai, your real machine under Claude Code).
- `.zip` files in `releases/` are binary artifacts committed to git; they are built from source via `build-skills.sh` and attached to per-skill GitHub Releases for non-programmer download.
- **Font fidelity is governed by one doctrine, `references/font-fidelity.md`, copied identically into both skills** (the same self-contained-packaging reason the magma brand and logos are duplicated per skill). It covers the three font problems (absent font, wrong cut, recipient's machine), the fail-loud preflight (`scripts/setup/font_preflight.py`), the metric-compatible substitution policy (Gelasio for Georgia, never a look-alike like Lora: verified 0.00% advance-width difference vs Georgia), and embedding for distribution. The two copies and the two `font_preflight.py` copies must stay in sync; brand files and SKILL.md point at the doctrine instead of restating it. When you change one copy, change the other in the same diff.

## Evaluation

- Skills with eval coverage keep artifacts in `<skill-name>-workspace/` (e.g. `branded-docx-workspace/`): `trigger-eval.json` + `eval_review.html` + a `README.md` explaining the snapshot. Raw loop output lives in `run-results/` and is gitignored — it's reproducible from the eval set.
- The SKILL.md `description` field has a **1024-character upload cap**. Measure before every commit: `python -c "import re,pathlib; md=pathlib.Path('skills/<name>/SKILL.md').read_text(encoding='utf-8'); print(len(re.search(r'description:\\s*\"([^\"]+)\"', md).group(1)))"`. Uploads silently reject longer values with *"field 'description' in SKILL.md must be at most 1024 characters."*
- On Windows, prefix `run_loop` invocations with `PYTHONUTF8=1 PYTHONIOENCODING=utf-8` — the default `cp1252` codec crashes when the live report writes a `✗` character.
- Re-run trigger evals whenever a skill description changes materially. Read per-query `trigger_rate`, not just the pass rate — a description that never fires gets a free ~50% score on balanced evals.
- Deeper teaching context lives in the main [README.md](./README.md) "Why I evaluate my skills" section and in each skill's workspace README. Don't duplicate that here.
