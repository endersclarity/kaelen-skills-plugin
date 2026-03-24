# Grant Application Drafter Skill

This skill transforms grant database entries into polished, funder-ready grant briefs through a multi-filter workflow.

## When to Use This Skill

Use this skill when you have:
- A grant opportunity researched and documented in the grant database
- The organization profile and supporting materials available
- Time to prepare a comprehensive brief (not rush applications)

## Workflow Overview

```
1. INPUT    → Grant database entry + org profile
2. DRAFT    → Generate verbose brief using template
3. ANALYZE  → Parse funder guidelines for hidden priorities
4. TAILOR   → Align draft to funder's language and values
5. HUMANIZE → Run human-writing filter for authentic voice
6. OUTPUT   → Polished brief ready for internal review
```

## Step 1: INPUT - Gather Source Materials

Before starting, ensure you have:

**Required:**
- Grant database entry (e.g., `planning/grant-database/watching/[grant-name].md`)
- Organization profile (`research/NORTH_STAR_PROFILE.md` or equivalent)
- Grant brief template (`grant-briefs/TEMPLATE.md`)

**Helpful:**
- Funder guidelines (fetch from program URL)
- Similar successful applications (if available)
- Previous briefs for this funder

## Step 2: DRAFT - Generate Verbose Brief

Create the initial draft using the template structure. Be VERBOSE at this stage - you can cut later but you can't add what you didn't capture.

**Template sections to complete:**
- Executive Summary
- Funder Profile
- Fit Assessment (5 criteria, scored 0-2 each)
- Project Description (title, summary, significance, scope, budget)
- Competitive Positioning
- Draft Proposal Narratives (Org Background, Need, Methodology)
- Supporting Materials Needed
- Timeline to Application
- Questions for Leadership

**Writing approach:**
- Include everything that might be relevant
- Mark unknowns with `[TBD]` or `[ASK HALEY]`
- Don't polish language yet - focus on substance
- Use organization's actual language from profile

**Output:** First draft saved to `grant-briefs/active/[grant-name]-draft.md`

## Step 3: ANALYZE - Parse Funder Guidelines

Adapt the job-description-analysis approach to analyze what the funder actually wants.

**Fetch the guidelines:**
```
Use WebFetch to retrieve current program guidelines from funder URL
```

**Analyze for:**

### Values & Philosophy (Explicit and Implicit)
- What does the funder say they value?
- What language do they use repeatedly?
- What do funded projects have in common?

### Requirements Analysis
- Mandatory elements (scholars, match, timeline)
- Priority themes (e.g., NEH's America250)
- Quantifiable expectations (funding rate, award size)

### Language & Terminology
- Critical keywords (must appear in application)
- Action verbs the funder uses
- Language gaps in your draft

### Strategic Analysis
- Ideal applicant profile
- Your competitive position
- Red flags to address

**Output:** Analysis summary identifying what to emphasize and what's missing

## Step 4: TAILOR - Align to Funder Priorities

Apply the analysis to strengthen the draft.

**Common tailoring actions:**

### Reframe the Project
- Update title to align with funder priorities
- Add thematic connections (e.g., America250 for NEH)
- Shift emphasis from your priorities to theirs

### Add Missing Language
- Insert keywords identified in analysis
- Use funder's terminology, not just yours
- Mirror their action verbs

### Strengthen Weak Sections
- Add specific evidence where claims are vague
- Name specific partners/scholars
- Address potential reviewer concerns proactively

### Fill Gaps
- Add sections the funder expects but draft lacked
- Connect your work to their priority areas
- Demonstrate alignment they care about

**Output:** Tailored draft with tracked changes (v1.1)

## Step 5: HUMANIZE - Run Human-Writing Filter

Apply the `human-writing` skill to remove AI patterns and add authentic voice.

**Key fixes:**

### Remove AI Patterns
- Cut over-enthusiastic openings
- Replace vague claims with specific evidence
- Delete corporate buzzwords
- Remove unnecessary hedging
- Kill generic transitions

### Add Human Voice
- Open with punchlines, not introductions
- Add conversational asides where appropriate
- Include honest limitations
- Use active voice, present tense
- Vary sentence structure

### Self-Check Questions
1. Would a human say this out loud?
2. Is every claim backed by evidence?
3. Could this sentence appear in any company's application?
4. Does this assume the reader is dumb?
5. Am I hedging because I'm uncertain?

**Focus areas for humanization:**
- Organization Background narrative
- Project Need & Impact narrative
- Project Design & Methodology narrative
- Executive Summary

**Output:** Humanized draft (v2.0) ready for review

## Step 6: OUTPUT - Final Deliverable

The polished brief should include:

### For Internal Review
- Executive summary with clear recommendation
- Fit assessment with scores and rationale
- Project concept with budget outline
- Questions for leadership clearly marked
- Timeline to application deadline

### For Application Development
- Draft narratives (polished, word-count aware)
- Budget summary
- Required attachments checklist
- Supporting materials recommendations

### Versioning
- v1.0: Initial verbose draft
- v1.1: Tailored for funder priorities
- v2.0: Humanized and polished

---

## Quick Reference: The Three Filters

| Filter | Purpose | Key Question |
|--------|---------|--------------|
| **Analyze** | Decode what funder actually wants | "What are they really looking for?" |
| **Tailor** | Align draft to funder language | "Does this speak their language?" |
| **Humanize** | Remove AI, add authentic voice | "Would a human say this out loud?" |

## Example Usage

```markdown
User: "I want to draft a grant brief for the NEH Public Humanities grant"

Steps:
1. Read grant database entry for NEH Public Humanities
2. Read organization profile
3. Generate verbose draft using TEMPLATE.md
4. Fetch NEH guidelines, analyze for priorities
5. Tailor draft with America250 framing, specific scholars
6. Humanize narratives with human-writing skill
7. Save as grant-briefs/active/neh-public-humanities-draft.md
```

## Files This Skill Uses

**Templates:**
- `grant-briefs/TEMPLATE.md` - Base template for all briefs

**Source Materials:**
- `planning/grant-database/` - Grant opportunity research
- `research/NORTH_STAR_PROFILE.md` - Organization details

**Referenced Skills:**
- `human-writing` - For Filter 3 (humanization)
- (Conceptually) `job-description-analysis` - Adapted for Filter 2

**Output Location:**
- `grant-briefs/active/[grant-name]-draft.md`

---

*Skill created: December 5, 2025*
*Based on workflow demonstrated with NEH Public Humanities grant brief*
