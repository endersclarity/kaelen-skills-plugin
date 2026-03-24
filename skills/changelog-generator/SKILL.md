---
name: changelog-generator
description: Automatically maintains CHANGELOG.md by tracking meaningful code changes from OpenSpec applications, git commits, and manual updates. Optimized for AI-assisted debugging with chronological entries including commit hashes, files changed, and technical context. This skill should be used when commits are made, OpenSpec proposals are applied, or when analyzing recent changes for debugging purposes.
---

# Changelog Generator

Automatically maintain CHANGELOG.md with technical entries optimized for AI-assisted debugging.

## Purpose

This skill ensures that every meaningful code change is documented in CHANGELOG.md with sufficient technical detail to support future debugging. The primary audience is AI (Claude Code) analyzing changes when investigating bugs or unexpected behavior.

## When to Use This Skill

Automatically activate when:

1. **After git commits** - User completes `git commit` command
2. **After OpenSpec applications** - User completes `/openspec:apply` command
3. **Manual changelog requests** - User mentions "changelog", "update changelog", or "what changed"
4. **During debugging** - User asks to check when something changed or broke

## How to Use This Skill

### Step 1: Detect Trigger Condition

Monitor for:
- Git commit completion (detect `git commit` in recent commands)
- OpenSpec proposal application (detect `/openspec:apply` completion)
- User mentions keywords: "changelog", "update changelog", "recent changes", "what changed"

### Step 2: Analyze Changes

Execute the bundled script to determine if changes are meaningful:

```bash
python scripts/analyze_changes.py
```

The script returns JSON indicating:
- `meaningful`: boolean - whether changes warrant a changelog entry
- `context_type`: string - category of change (Feature, Fix, Refactor, OpenSpec, etc.)
- `files`: array - list of changed files
- `commit`: object - commit hash, message, author, date

**If changes are not meaningful** (docs-only, no changes, etc.), skip changelog update and inform user: "No meaningful code changes detected. Skipping changelog update."

**If changes are meaningful**, proceed to Step 3.

### Step 3: Check for CHANGELOG.md

Verify CHANGELOG.md exists in project root:

```bash
ls CHANGELOG.md
```

If it doesn't exist, create it with this header:

```markdown
# Changelog

All notable changes to this project will be documented in this file.

Format: Chronological entries with commit hashes, files changed, and technical context.
Audience: AI-assisted debugging and developer reference.

---

```

### Step 4: Generate Changelog Entry

Using the analysis results, create an entry following this format:

```markdown
### YYYY-MM-DD HH:MM - [Context Type]

**Commit**: `hash` (or "uncommitted" if no commit)
**Files Changed**:
- path/to/file1.ext
- path/to/file2.ext

**Summary**: [1-2 sentence description of what changed and why]

**Details**:
[Technical specifics for debugging:
- What functions/components were added/modified
- What behavior changed
- Any breaking changes
- Dependencies added/removed
- Configuration changes]

---

```

**Context Types**:
- `[Feature]` - New functionality
- `[Fix]` - Bug repair
- `[OpenSpec]` - Proposal application
- `[Refactor]` - Code restructuring
- `[Config]` - Configuration changes
- `[Security]` - Security-related
- `[Performance]` - Performance improvements
- `[Change]` - General changes

**Deriving the Summary and Details**:
- Extract summary from commit message
- For OpenSpec applications, note which proposal was applied
- List specific functions, components, or modules affected
- Highlight behavior changes
- Note any breaking changes or important side effects

### Step 5: Append to CHANGELOG.md

Read the current CHANGELOG.md, locate the `---` separator after the header, and insert the new entry immediately after it (newest entries first).

Use the Edit tool to add the new entry without overwriting existing content.

### Step 6: Confirm

Provide brief confirmation to user:

```
✓ Updated CHANGELOG.md with [Context Type] from [source]
```

## Example Workflows

### Example 1: After Feature Commit

**Trigger**: User runs `git commit -m "feat: add JWT authentication"`

**Script Output**:
```json
{
  "meaningful": true,
  "context_type": "Feature",
  "files": ["src/auth/AuthProvider.tsx", "src/auth/jwt.ts"],
  "commit": {
    "hash": "a3f5d9c",
    "message": "feat: add JWT authentication",
    "author": "User",
    "date": "2025-10-26 14:30:00"
  }
}
```

**Entry Added**:
```markdown
### 2025-10-26 14:30 - [Feature]

**Commit**: `a3f5d9c`
**Files Changed**:
- src/auth/AuthProvider.tsx
- src/auth/jwt.ts

**Summary**: Added JWT authentication system with token refresh logic.

**Details**:
- Implemented AuthProvider context component
- Created JWT token generation and validation utilities
- Added token refresh mechanism with 15-minute expiry
- Integrated with existing user authentication flow

---
```

### Example 2: After OpenSpec Application

**Trigger**: User completes `/openspec:apply changes/004-recovery-dashboard`

**Script Output**:
```json
{
  "meaningful": true,
  "context_type": "OpenSpec",
  "files": ["components/screens/RecoveryDashboard.tsx", "types/recovery.ts"],
  "commit": {
    "hash": "b8e2f1a",
    "message": "proposal: apply 004-recovery-dashboard",
    "author": "User",
    "date": "2025-10-26 15:45:00"
  }
}
```

**Entry Added**:
```markdown
### 2025-10-26 15:45 - [OpenSpec]

**Commit**: `b8e2f1a`
**Files Changed**:
- components/screens/RecoveryDashboard.tsx
- types/recovery.ts

**Summary**: Applied OpenSpec proposal 004 - Recovery Dashboard implementation.

**Details**:
- Implemented RecoveryDashboard screen component
- Added recovery metrics types and interfaces
- Created muscle heat map visualization
- Integrated with existing fitness tracking system

---
```

### Example 3: Manual Request

**User**: "Update the changelog with recent bug fixes"

**Action**:
1. Run `scripts/analyze_changes.py` to detect recent changes
2. Generate entry based on findings
3. Append to CHANGELOG.md
4. Confirm: "✓ Updated CHANGELOG.md with [Fix] from recent commits"

### Example 4: Docs-Only Changes (Skip)

**Trigger**: User commits only README.md changes

**Script Output**:
```json
{
  "meaningful": false,
  "reason": "docs_only",
  "files": ["README.md"]
}
```

**Action**: Skip changelog update. Inform user: "No meaningful code changes detected (docs-only). Skipping changelog update."

## Important Notes

- **Never overwrite** existing CHANGELOG.md content - always append
- **Newest entries first** - insert after header separator
- **Technical detail over marketing** - optimize for debugging, not user announcements
- **Skip trivial changes** - only log when code functionality is affected
- **Chronological accuracy** - use actual commit timestamp when available
- **AI-optimized** - format for fast scanning during debugging sessions

## Bundled Resources

### scripts/analyze_changes.py

Python script that analyzes git changes and determines if they're meaningful. Returns JSON with change details or indication that changes should be skipped.

Execute this script first to determine whether to proceed with changelog update.
