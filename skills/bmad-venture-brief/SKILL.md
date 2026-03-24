---
name: bmad-venture-brief
description: Create hybrid venture briefs combining BMAD product brief with lean anti-goals, kill-trigger experiments, and decision logs. Use when user says "create venture brief", "venture brief", or after /validate produces a GREEN result.
argument-hint: "--headless or -H for autonomous mode, path to validation report, venture name"
---

# Venture Brief

## Overview

Produce a hybrid venture brief that combines the structured depth of a BMAD product brief with three lean-methodology sections that standard briefs miss: anti-goals (explicit scope exclusions), kill-trigger experiments (falsifiable hypotheses with measurable thresholds), and a decision log (audit trail from validation). The workflow ingests existing validation data and project context, delegates core brief generation to `bmad-product-brief` in autonomous mode, then appends the three injection sections. Output is a single document ready to feed into PRD creation. Designed for the post-validation phase — when an idea has passed the /validate pipeline and needs a concrete brief before architecture and implementation.

## Activation Mode Detection

Check activation context immediately:

1. **Headless mode**: If the user passes `--headless` or `-H` flags, or provides a path to a validation report as input:
   - Skip questions, load all context autonomously, produce complete brief
   - If validation report path provided, use it directly
   - If not, search for `validation-report-*.md` in the current project's startup-lab directory

2. **Interactive mode** (default): Ask the user which venture to brief, then proceed

## On Activation

1. **Load config via bmad-init skill** — Store all returned vars for use:
   - Use `{user_name}` from config for greeting
   - Use `{communication_language}` for all communications
   - Use `{document_output_language}` for output documents
   - Use `{planning_artifacts}` for output location

2. In interactive mode, **greet user** as `{user_name}`, speaking in `{communication_language}`

3. **Proceed to workflow steps below**

## Workflow Steps

### Step 1: Context Load

Gather all available context for the venture being briefed. Read these files if they exist:

- **Validation report** — the /validate output (path provided by user, or auto-discovered)
- **thinking.md** — the running analysis log from the startup-lab workspace
- **Venture CLAUDE.md** — from the venture's directory (user provides path or auto-discovered from openclaw workspace)
- **Worktree briefs** — any prior brief experiments in `build-create/startup-lab/briefs/`

Build a **structured context summary** with these sections:
- Idea (1-2 sentences)
- Validation score and verdict
- Key research findings (market, competition, pricing)
- Pre-mortem top risks
- Mom Test insights (if available)
- Kill criteria already set
- Existing decisions and their rationale

If headless: proceed directly to Step 2 with all context loaded.
If interactive: present the context summary and ask "Does this capture everything, or should I add context?"

### Step 2: Core Brief Generation

Invoke the `bmad-product-brief` skill in autonomous mode (`-A` flag) with the structured context summary as input.

Pass the full context summary as the initial input so bmad-product-brief can generate the standard brief sections (executive summary, problem statement, proposed solution, target users, goals & metrics, MVP scope, post-MVP vision, technical considerations, constraints & assumptions, risks, next steps) without prompting the user.

Wait for bmad-product-brief to complete. Store its output as `{core_brief}`.

### Step 3: Anti-Goals Injection

After the core brief is generated, create an Anti-Goals section based on the validation data and lean methodology principles.

Generate a table of 6-10 anti-goals following this pattern:

```markdown
## Anti-Goals

What we are explicitly NOT doing and why:

| Anti-Goal | Reason |
|-----------|--------|
| [Thing we're not doing] | [Why not — usually: premature, distracting, or unvalidated] |
```

Source anti-goals from:
- Validation pre-mortem (things that would cause failure if attempted)
- MVP scope exclusions from the core brief
- Patterns from the lean brief template: no SaaS before service, no hiring before PMF, no expansion before local proof, no AI language in marketing
- Any "out of scope" items that need explicit reinforcement

Each anti-goal must have a specific, defensible reason — not just "too early."

### Step 4: Kill-Trigger Experiments Injection

Create 3 concrete experiments with falsifiable hypotheses. Each experiment follows this structure:

```markdown
## Kill-Trigger Experiments

### Experiment 1: [Name]
**Timeline:** [Days/weeks]
**Hypothesis:** [Testable statement — "We believe X will Y because Z"]
**Method:** [Numbered steps to run the experiment]
**Success criteria:** [Specific, measurable threshold]
**Kill trigger:** [What result means stop — be specific]
```

Source experiments from:
- Validation report's Mom Test questions and lean plan
- The venture's kill criteria from CLAUDE.md
- The most uncertain assumptions from the pre-mortem

Experiments should be ordered by risk: test the most dangerous assumption first.

### Step 5: Decision Log Injection

Create a decision log that captures choices made during validation:

```markdown
## Decision Log

| Date | Decision | Rationale |
|------|----------|-----------|
| [YYYY-MM-DD] | [What was decided] | [Why — reference research or analysis] |
```

Source decisions from:
- thinking.md timestamps and section headers
- Validation report's recommended next steps
- Venture CLAUDE.md's evolution (score changes, criteria updates)
- Any pivots or adjustments made during the validation process

### Step 6: Compile & Output

Assemble the final brief:

1. Core brief from Step 2 (`{core_brief}`)
2. Anti-Goals section from Step 3
3. Kill-Trigger Experiments section from Step 4
4. Decision Log section from Step 5

Write the compiled brief to `{planning_artifacts}/brief.md` (or `docs/brief.md` if planning_artifacts is not configured).

If interactive: present the completed brief and ask for feedback.
If headless: write the file and report completion with a one-paragraph summary.

## External Skills

This workflow uses:
- `bmad-product-brief` — Core brief generation (invoked in autonomous mode)
- `bmad-init` — Configuration loading
