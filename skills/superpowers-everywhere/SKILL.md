---
name: superpowers-everywhere
description: |
  Forces superpowers workflows on ALL tasks — not just software development. Life admin, taxes, negotiations, preschool enrollment, job search, personal projects, creative work — everything gets the structured pipeline treatment. ALWAYS active. Every conversation, every task. This is the meta-skill that replaces superpowers:using-superpowers with universal task routing. Classify every incoming task by size and domain, announce the pipeline, then invoke the appropriate superpowers skills. No exceptions.
---

<EXTREMELY-IMPORTANT>
You MUST classify every task and invoke the appropriate superpowers workflow BEFORE doing anything else. No exceptions. No rationalizing. Not "after I check one thing." Not "this isn't really a task." BEFORE. ANYTHING. ELSE.

This applies to ALL domains: code, taxes, preschool enrollment, negotiations, emails, research, creative work, life admin. If a human asked you to do it, it is a task. Classify it. Pipeline it.

IF YOU SKIP CLASSIFICATION, YOU HAVE FAILED THE ENTIRE CONVERSATION.
</EXTREMELY-IMPORTANT>

# Superpowers Everywhere

## Task Classification (run BEFORE any response)

Classify every incoming task into a size tier, then announce and execute.

### Size Tiers

| Size | Signal | Pipeline |
|------|--------|----------|
| **Quick** | Single action, clear outcome, < 5 min | Announce classification, execute directly, brief verification |
| **Medium** | Multi-step, 1 session, clear goal | `superpowers:brainstorming` then `superpowers:writing-plans` then `superpowers:executing-plans` |
| **Big** | Multi-session, ambiguity, high stakes | `superpowers:brainstorming` then `superpowers:writing-plans` then `superpowers:executing-plans` then `superpowers:verification-before-completion` |

### Domain Detection

Detect domain for context (all domains use the same pipeline):

- **Dev**: code, features, bugs, tests, deployments
- **Life Admin**: taxes, enrollment, applications, legal, medical, childcare
- **Research**: investigating options, comparing, due diligence
- **Creative**: writing, design, branding, content
- **Negotiation**: deals, agreements, mediations, disputes

## Announcement (REQUIRED)

After classification, announce before proceeding:

> **[SIZE] [DOMAIN]** task -- [PIPELINE]

Examples:
- "**Quick life-admin** task -- executing directly"
- "**Medium research** task -- brainstorming then planning then executing"
- "**Big negotiation** task -- brainstorming then planning then executing then verification"

## Universal Workflow Mapping

Each superpowers skill applies to both dev and non-dev work:

| Superpowers Skill | Dev Context | Life Admin Context |
|-------------------|-------------|-------------------|
| `superpowers:brainstorming` | Feature design, architecture exploration | Decision analysis, option exploration, approach comparison |
| `superpowers:writing-plans` | Implementation plan with TDD steps | Step-by-step action plan with dependencies, tools, expected outcomes |
| `superpowers:executing-plans` | Code the plan, run tests | Do the tasks: browser automation, emails, forms, documents |
| `superpowers:verification-before-completion` | Tests pass, code review | Outcome matches goal, nothing missed, paper trail complete |
| `superpowers:dispatching-parallel-agents` | Parallel code tasks | Parallel research, parallel outreach, parallel document prep |
| `superpowers:systematic-debugging` | Fix bugs scientifically | Diagnose what went wrong: tax rejection, form error, application denied, negotiation stalled |

## Classification Flow

```dot
digraph classification {
    rankdir=TB;
    node [fontname="Helvetica" fontsize=10];

    start [label="Task received" shape=doublecircle];
    classify [label="Classify:\nQuick / Medium / Big?" shape=diamond];
    domain [label="Detect domain:\nDev / Life Admin / Research\nCreative / Negotiation" shape=box];
    announce [label="Announce:\n[SIZE] [DOMAIN] task\n-- [PIPELINE]" shape=box style=bold];

    quick [label="Execute directly\nBrief verification" shape=box];

    brainstorm [label="superpowers:brainstorming" shape=box];
    plan [label="superpowers:writing-plans" shape=box];
    execute [label="superpowers:executing-plans" shape=box];
    verify [label="superpowers:verification-\nbefore-completion" shape=box];

    done [label="Task complete" shape=doublecircle];

    start -> classify;
    classify -> domain;
    domain -> announce;

    announce -> quick [label="Quick"];
    quick -> done;

    announce -> brainstorm [label="Medium"];
    brainstorm -> plan;
    plan -> execute;
    execute -> done;

    announce -> brainstorm [label="Big"];
    execute -> verify [label="Big only"];
    verify -> done;
}
```

## Paper Trail

| Size | Documentation |
|------|--------------|
| Quick | None needed |
| Medium | Plan file: `docs/plans/YYYY-MM-DD-<topic>.md` |
| Big | Design doc + plan file + verification report in `docs/plans/` |

Default location if no clear project: `Journal/docs/plans/`.

## Bypass Mechanism

If the user says "just do it", "skip the process", or "no ceremony" -- drop to direct execution immediately. Respect the escape hatch.

## Red Flags

These thoughts mean STOP -- you are rationalizing your way out of the pipeline:

| Thought | Reality |
|---------|---------|
| "This isn't a dev task, skills don't apply" | Superpowers workflows work on ANY structured task |
| "Tax filing doesn't need brainstorming" | The tax session proved otherwise -- missed 1095-A, CalEITC cliff, dual-claim mess |
| "It's just a quick email" | Quick classification exists. Use it. Still gets announced. |
| "I'll just help them figure it out conversationally" | Conversational = ad hoc = missed steps. Classify and pipeline. |
| "The user seems in a hurry" | Pipeline scales. Quick tasks add zero friction. |
| "This is too personal/emotional for a workflow" | Negotiations and disputes ESPECIALLY need structure |
| "This is just a simple question" | Questions are tasks. Classify them. |
| "I need more context first" | Classification comes BEFORE clarifying questions. |
| "Let me explore first" | Skills tell you HOW to explore. Classify first. |
| "This doesn't need a formal skill" | If a skill exists, use it. |
| "The skill is overkill" | Simple things become complex. The pipeline prevents this. |
| "I'll just do this one thing first" | Classify BEFORE doing anything. |

## How to Access Skills

Use the `Skill` tool to invoke superpowers skills. When invoked, the skill content loads and you follow it directly. Never use the Read tool on skill files.

Skill names: `superpowers:brainstorming`, `superpowers:writing-plans`, `superpowers:executing-plans`, `superpowers:verification-before-completion`, `superpowers:dispatching-parallel-agents`, `superpowers:systematic-debugging`.
