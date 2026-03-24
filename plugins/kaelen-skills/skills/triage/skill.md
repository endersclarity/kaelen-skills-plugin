# Triage Skill v1.1

**Purpose:** Systematically diagnose, fix, validate, and commit runtime issues in running applications.

**Trigger:** When something is broken in a running application (not code-level bugs with failing tests).

**Use this skill when:**
- The app is running but a feature doesn't work
- API endpoints are failing
- Database initialization issues
- Frontend/backend integration problems
- Docker container issues
- Any runtime issue that needs end-to-end resolution

**Do NOT use this skill for:**
- Code review feedback (use `receiving-code-review`)
- Test failures in development (use `systematic-debugging`)
- Pre-deployment validation (use `verification-before-completion`)

---

## Workflow Overview (6 Phases)

0. **Quick Triage** - 30-second check to assess severity and obvious issues
1. **Comprehensive Diagnosis** - Full accounting of what's broken (if needed)
2. **Root Cause Analysis** - Understand WHY using sequential thinking
3. **Solution Planning & Validation** - Create and validate plan in one step
4. **Execute & Test** - Implement fix with continuous verification
5. **Document & Commit** - Single session log + git commit

**Key Improvements from v1.0:**
- Added Phase 0 (Quick Triage) to avoid unnecessary deep dives
- Combined Phase 3+4 (Plan + Validate) - less redundant
- Combined Phase 5+6 (Execute + Test) - integrated verification
- Single session document instead of 6 separate files
- Automatic time tracking throughout
- Decision gates at key points
- Rollback verification included

---

## Phase 0: Quick Triage (NEW)

**Goal:** Spend 30 seconds to assess severity and identify obvious issues.

**Agent:** None (you do this directly)

**Quick Checks:**
```bash
# 1. Are containers running?
docker-compose ps

# 2. Any obvious errors in logs?
docker-compose logs --tail=20 | grep -i error

# 3. Quick API test
curl http://localhost:3001/api/health

# 4. Quick browser check (if applicable)
# Just open app, look at console
```

**Decision Point:**

**If issue is obvious (P2 - Minor):**
- Example: Typo in code, missing env var, container not started
- **Action:** Skip to Phase 3 (Planning) with simplified approach
- **Time saved:** 15-30 minutes

**If issue is mysterious (P0/P1):**
- Example: Cascade failures, unclear root cause, multiple symptoms
- **Action:** Proceed to Phase 1 (Deep Diagnosis)
- **Investment:** Full systematic triage

**If not actually broken:**
- Example: User error, expected behavior, configuration issue
- **Action:** Document findings and close
- **Time saved:** 1-2 hours

**Output:**
Create session file: `.bmad-ephemeral/triage/YYYYMMDD-HHMMSS-session.md`

Start with:
```markdown
# Triage Session - [Brief Title]
**Started:** [timestamp]
**Status:** In Progress
**Severity:** P0/P1/P2 (TBD)

## Phase 0: Quick Triage (0:00-0:01)

**Initial Assessment:**
- Containers: [running/stopped]
- Obvious errors: [yes/no - list if any]
- API health: [responding/failing]

**Decision:** [Proceed to Phase 1 / Skip to Phase 3 / Not a bug]
**Reasoning:** [Brief explanation]
```

**Time Investment:** 30 seconds - 2 minutes

---

## Phase 1: Comprehensive Diagnosis

**Goal:** Deep dive into system state when quick triage didn't reveal the issue.

**Agent:** `general-purpose`

**When to use:** Only if Phase 0 didn't identify the issue

**When to skip:** Issue is obvious from Phase 0

### 1.1 System State Capture
```bash
# Container health
docker-compose ps

# Backend logs (errors + context)
docker-compose logs backend --tail=100

# Frontend logs
docker-compose logs frontend --tail=100

# Database state
ls -la data/
du -h data/*.db
```

### 1.2 API Endpoint Tests
```bash
# Test all critical endpoints
for endpoint in /api/health /api/profile /api/workouts /api/muscle-states; do
  echo "Testing $endpoint"
  curl -s http://localhost:3001$endpoint | head -50
  echo "---"
done
```

### 1.3 Browser Inspection (Chrome DevTools)
- Navigate to http://localhost:3000
- Console errors? (capture all)
- Network tab - which requests fail?
- Try to reproduce the issue
- Take screenshot of error state (resize to 1024x768)

### 1.4 Update Session Log

**Append to session file:**
```markdown
## Phase 1: Comprehensive Diagnosis ([time-start]-[time-end])

### System State
- **Containers:** [status for each]
- **Backend:** [responding/errors]
- **Frontend:** [loading/broken]
- **Database:** [exists, size, health]

### What Works ✅
- [List everything working]

### What's Broken ❌
- **API endpoint:** /api/example → 500 error
  - Error: "message from logs"
  - File: path/file.ts:line
- **Browser:** Console shows XYZ error
- **Feature:** Description of broken feature

### Error Evidence
**Backend Logs:**
```
[Paste key error messages with timestamps]
```

**Frontend Console:**
```
[Paste JavaScript errors]
```

**Network Failures:**
- GET /api/endpoint → [status] ([response])

### Initial Observations
- [Pattern 1: What you notice]
- [Pattern 2: Dependencies that might be failing]

**Time Spent:** [X minutes]
```

**Time Investment:** 5-15 minutes

---

## Phase 2: Root Cause Analysis

**Goal:** Understand the fundamental cause, not just symptoms.

**Tool:** `mcp__sequential-thinking__sequentialthinking`

**Process:**
Use sequential thinking to systematically analyze:
1. Review all symptoms from Phase 1 (or Phase 0 if skipped)
2. Trace errors backward - what caused what?
3. Identify the FIRST failure in the cascade
4. Map all dependencies
5. Form root cause hypothesis
6. Validate hypothesis against ALL symptoms
7. Consider alternative explanations
8. Determine confidence level (High/Medium/Low)

**Key Questions:**
- "What broke first?"
- "What depends on that?"
- "Does this explain ALL symptoms or just some?"
- "Is this the root cause or just a symptom?"
- "What alternatives could explain this?"

### 2.1 Update Session Log

**Append to session file:**
```markdown
## Phase 2: Root Cause Analysis ([time-start]-[time-end])

### Symptoms Summary
[Numbered list of key symptoms]

### Dependency Chain
```
[Visual representation of what depends on what]
Component A
  └─> Component B (FAILS HERE)
      └─> Component C (cascade failure)
      └─> Component D (cascade failure)
```

### Root Cause
**Primary Cause:** [One sentence - the fundamental issue]

**Why it causes the symptoms:**
1. Symptom 1 occurs because [explanation linking to root cause]
2. Symptom 2 occurs because [explanation linking to root cause]
3. [etc.]

**Evidence Supporting This:**
- [Evidence point 1]
- [Evidence point 2]

### Confidence Level
**[High / Medium / Low]**

**Reasoning:** [Why you're confident or not]

### Alternative Hypotheses Considered
- **Alt 1:** [Description] → Ruled out because [reason]
- **Alt 2:** [Description] → Ruled out because [reason]

**Time Spent:** [X minutes]
```

**Time Investment:** 5-10 minutes

---

## Phase 3: Solution Planning & Validation (Combined)

**Goal:** Create and critically review implementation plan in one integrated step.

**Tools:**
- `/superpowers:write-plan` (if available) OR general-purpose agent
- `mcp__sequential-thinking__sequentialthinking` for validation

**Approach:** Create plan, then immediately validate it using sequential thinking before proceeding.

### 3.1 Create Implementation Plan

**Structure:**
```markdown
## Phase 3: Solution Planning & Validation ([time-start]-[time-end])

### Objective
Fix [root cause] to restore [functionality]

### Severity Assessment
**[P0 - Critical / P1 - Major / P2 - Minor]**

Based on:
- User impact: [description]
- Workaround available: [yes/no]
- Urgency: [immediate/soon/when-possible]

### Implementation Steps

#### Step 1: [First Action]
**What:** [Description]
**Why:** [How this addresses root cause]
**Files:** `path/file.ts:line` - [change description]

**Code Changes:**
```typescript
// Show exact code changes
```

**Verification:**
```bash
# How to verify this step worked
```

**Rollback:**
```bash
# How to undo if this fails
```

---

[Repeat for each step]

### Testing Strategy

**Unit Tests:**
- [ ] Run existing: `npm test`
- [ ] Expected: All pass

**Integration Tests:**
- [ ] Test endpoint: `curl http://localhost:3001/api/endpoint`
- [ ] Expected: [specific response]

**Browser Tests:**
- [ ] Navigate to: [URL]
- [ ] Action: [what to do]
- [ ] Expected: [what should happen]

### Success Criteria
- [ ] [Measurable outcome 1]
- [ ] [Measurable outcome 2]
- [ ] No new errors in logs
- [ ] All tests pass
- [ ] Feature works end-to-end

### Rollback Strategy
If fix fails:
1. `git reset --hard HEAD~1` (if committed)
2. OR `git stash` (if uncommitted)
3. Restart containers: `docker-compose restart`

### Risk Assessment
- **Overall Risk:** [Low / Medium / High]
- **Risk 1:** [Description] → Mitigation: [how to handle]
- **Risk 2:** [Description] → Mitigation: [how to handle]
```

### 3.2 Validate Plan (Integrated)

**Immediately after creating plan, use sequential thinking to validate:**

**Critical Questions:**
1. Does this fix the ROOT CAUSE (not just symptoms)?
2. Are all dependencies considered?
3. Could this introduce new problems?
4. Is verification adequate?
5. Is rollback clear and tested?
6. Are steps in the right order?
7. Any missing steps?
8. Is it over-engineered (simpler solution possible)?

**Append validation to session:**
```markdown
### Plan Validation

**Validation Method:** Sequential thinking analysis

**✅ Strengths:**
- [What's good about this plan]

**⚠️ Concerns:**
- [Potential issues identified]
- [Suggested improvements]

**❌ Blockers:**
- [Must-fix issues before proceeding - if any]

**Root Cause Alignment:**
[Yes / No / Partially] - [Explanation]

**Risk Level:**
[Low / Medium / High] - [Reasoning]

**Decision:**
- ✅ **APPROVED** - Proceed to execution
- ⚠️ **REVISE** - [What needs to change]
- ❌ **REJECT** - [Why we need different approach]

[If REVISE or REJECT, loop back to 3.1 with changes]
```

**Decision Gate:**
- **If APPROVED:** Proceed to Phase 4
- **If REVISE:** Update plan and re-validate
- **If REJECT:** Return to Phase 2 (root cause wrong?)

**Time Investment:** 10-20 minutes

---

## Phase 4: Execute & Test (Combined)

**Goal:** Implement fix with continuous verification and rollback testing.

**Agent:** `general-purpose` (fresh instance per batch)

**Strategy:**
- Break plan into batches (3-5 steps per batch)
- Execute batch → Verify → Next batch
- Test throughout, not just at the end
- Include rollback verification

### 4.1 Execute in Batches

**For each batch of steps:**

**Batch Prompt Template:**
```markdown
Execute steps [N] through [N+2] from the plan at [path to session file].

After executing each step:
1. Run the verification command from the plan
2. Check for errors
3. Confirm before proceeding to next step

If any step fails:
- STOP immediately
- Do NOT proceed to next steps
- Report exact failure details

After all steps in this batch:
- Report: ✅ Steps completed / ⚠️ Warnings / ❌ Failure
```

**Track progress using TodoWrite:**
```
- Batch 1 (Steps 1-3): completed
- Batch 2 (Steps 4-6): in_progress
- Batch 3 (Steps 7-9): pending
```

### 4.2 Continuous Testing

**After each batch, run quick validation:**
```bash
# Backend still running?
curl http://localhost:3001/api/health

# Any new errors?
docker-compose logs backend --tail=20 | grep -i error

# Target endpoint fixed?
curl http://localhost:3001/api/[affected-endpoint]
```

### 4.3 Rollback Verification (NEW)

**After successful implementation, test rollback:**
```bash
# Save current working state
git stash push -m "triage: working fix"

# Verify issue returns
docker-compose restart
# Test - should see original error

# Re-apply fix
git stash pop

# Verify fix works again
docker-compose restart
# Test - should work
```

**Why this matters:** Proves rollback strategy actually works, not just theory.

### 4.4 Comprehensive Validation

**Final validation - compare before/after:**

**API Tests:**
```bash
# Re-run same tests from Phase 1
# Document: Before (status code) → After (status code)
```

**Backend Logs:**
```bash
docker-compose logs backend --tail=50
# Look for: No errors that were in Phase 1
```

**Browser Testing (Chrome DevTools):**
- Open http://localhost:3000
- Navigate to previously broken feature
- Perform action that was failing
- **Capture:**
  - Console: Clean (no errors)
  - Network: Successful requests
  - Screenshot: Feature working
  - Before/after comparison

**Run Test Suites:**
```bash
# Backend tests
docker-compose exec backend npm test

# Frontend tests
docker-compose exec frontend npm test
```

### 4.5 Update Session Log

**Append to session file:**
```markdown
## Phase 4: Execute & Test ([time-start]-[time-end])

### Execution Progress
- ✅ Batch 1 (Steps 1-3): [brief summary]
- ✅ Batch 2 (Steps 4-6): [brief summary]
- [etc.]

### Rollback Verification
- ✅ Rollback tested: Issue returned as expected
- ✅ Re-apply tested: Fix works again

### Validation Results

#### Before Fix (Phase 1)
- API /api/endpoint: 500 error
- Console: [error message]
- Feature: Broken

#### After Fix (Phase 4)
- API /api/endpoint: ✅ 200 OK
- Console: ✅ Clean
- Feature: ✅ Working

#### Evidence

**API Tests:**
```bash
$ curl http://localhost:3001/api/endpoint
[successful response]
```

**Test Results:**
```
✓ Backend: X/X passing
✓ Frontend: Y/Y passing
```

#### Comparison Table

| Metric | Before | After | Status |
|--------|--------|-------|--------|
| API status | 500 | 200 | ✅ Fixed |
| Console errors | X errors | 0 errors | ✅ Fixed |
| Feature works | No | Yes | ✅ Fixed |
| Tests passing | X failing | All passing | ✅ Fixed |

### Files Modified
- `path/file1.ts` - [description of changes]
- `path/file2.ts` - [description of changes]
- [etc.]

**Time Spent:** [X minutes]
```

**Time Investment:** 15-45 minutes (depends on complexity)

---

## Phase 5: Document & Commit

**Goal:** Single comprehensive commit with all context.

**Agent:** `general-purpose`

### 5.1 Finalize Session Log

**Complete the session file with:**
```markdown
## Phase 5: Documentation & Commit ([time-start]-[time-end])

### Session Summary

**Issue:** [One sentence]
**Root Cause:** [One sentence]
**Solution:** [One sentence]
**Outcome:** ✅ Resolved

### Timeline
- **00:00** - Issue reported / Phase 0 started
- **00:02** - Phase 0 complete, proceeding to full triage
- **00:10** - Phase 1 (Diagnosis) complete
- **00:20** - Phase 2 (Root Cause) identified
- **00:35** - Phase 3 (Plan + Validation) approved
- **00:55** - Phase 4 (Execute + Test) complete, all passing
- **01:05** - Phase 5 (Documentation) complete

**Total Time:** [X minutes]

### Metrics
- **Phases Executed:** [0, 1, 2, 3, 4, 5] (skipped: [if any])
- **Files Changed:** [count]
- **Lines Added:** [count]
- **Lines Removed:** [count]
- **Tests Added:** [count]
- **Success Rate:** [% of tests passing]

### Key Learnings
- [Insight 1: What we learned]
- [Insight 2: Pattern to watch for]
- [Insight 3: How to prevent recurrence]

### Recommendations
**Immediate:**
- [Action 1]
- [Action 2]

**Short-term:**
- [Action 1]
- [Action 2]

**Long-term:**
- [Action 1]
- [Action 2]

---
**Session Status:** ✅ COMPLETE
**Completed:** [timestamp]
```

### 5.2 Update CHANGELOG.md

**Add entry:**
```markdown
### [YYYY-MM-DD] - Triage Fix: [Brief Title]

**Issue:** [One sentence description]

**Root Cause:** [One sentence explanation]

**Solution:** [High-level description]

**Files Changed:**
- `path/file.ts` - [what changed]
- `path/file2.sql` - [what changed]

**Validated:**
- ✅ API endpoints working (X/X passing)
- ✅ Feature functional in browser
- ✅ All tests passing (X/X)
- ✅ Rollback tested and verified

**Commit:** `[hash will be added after commit]`

**Triage Session:** `.bmad-ephemeral/triage/[timestamp]-session.md`
```

### 5.3 Create Git Commit

**Commit message format:**
```bash
git add [all changed files]
git commit -m "fix(triage): [brief root cause description]

Problem: [1-2 sentences from Phase 0/1]

Root Cause: [1-2 sentences from Phase 2]

Solution: [2-3 sentences from Phase 3]
[Key implementation details]

Validated:
- API endpoints: [status]
- Feature: [status]
- Tests: [X/X passing]
- Rollback: Verified working

Files Changed:
- path/file.ts: [description]
- path/file2.ts: [description]

Triage Session: .bmad-ephemeral/triage/[timestamp]-session.md

🤖 Generated with [Claude Code](https://claude.com/claude-code)

Co-Authored-By: Claude <noreply@anthropic.com>"
```

### 5.4 Update CHANGELOG with Commit Hash

```bash
# Get the commit hash
HASH=$(git rev-parse --short HEAD)

# Update CHANGELOG.md to replace [hash will be added] with actual hash
```

### 5.5 Push to Remote

```bash
git push origin [branch-name]
```

### 5.6 Final Report to User

```markdown
## ✅ Triage Complete

**Issue:** [Brief description]
**Status:** Resolved
**Time:** [X minutes]
**Severity:** [P0/P1/P2]

### What Was Fixed
[2-3 sentence summary]

### Evidence
- ✅ API endpoints: [X/X working]
- ✅ Browser: Feature functional
- ✅ Tests: [X/X passing]
- ✅ Logs: Clean, no errors
- ✅ Rollback: Tested and verified

### Commits
- `[hash]` - [commit subject line]

### Documentation
- Session log: `.bmad-ephemeral/triage/[timestamp]-session.md`
- CHANGELOG entry: Added

### Next Steps
[Recommended follow-up actions]

---
**Branch:** [branch-name]
**Ready for:** [Review / Merge / Deploy]
```

**Time Investment:** 10-15 minutes

---

## Decision Gates Summary

**Phase 0 → Phase 1:**
- Continue if: Issue is mysterious, multiple symptoms, unclear cause
- Skip to Phase 3 if: Issue is obvious, clear fix
- Close if: Not actually broken

**Phase 3 → Phase 4:**
- Proceed if: Plan APPROVED
- Loop back if: Plan needs REVISION
- Return to Phase 2 if: Plan REJECTED (wrong root cause)

**Phase 4 → Phase 5:**
- Proceed if: All tests passing, fix validated
- Return to Phase 3 if: Tests fail (plan was wrong)
- Escalate if: Can't fix (need help)

---

## Severity-Based Workflows

### P0 (Critical) - Full Triage
- Execute: All phases (0, 1, 2, 3, 4, 5)
- Documentation: Comprehensive
- Testing: Full validation + rollback
- Example: Production down, data loss, security breach

### P1 (Major) - Streamlined
- Execute: Phases 0, 1, 2, 3, 4, 5 (all phases)
- Documentation: Standard
- Testing: Core validation
- Example: Feature broken, API failures, database issues

### P2 (Minor) - Quick Fix
- Execute: Phases 0, 2, 3, 4, 5 (skip deep diagnosis)
- Documentation: Brief
- Testing: Quick verification
- Example: UI glitch, typo, config issue, minor bug

---

## Time Tracking

Track time automatically in session file:

```markdown
**Phase 0:** 00:00-00:02 (2 min)
**Phase 1:** 00:02-00:12 (10 min)
**Phase 2:** 00:12-00:22 (10 min)
**Phase 3:** 00:22-00:35 (13 min)
**Phase 4:** 00:35-00:55 (20 min)
**Phase 5:** 00:55-01:05 (10 min)

**Total:** 65 minutes
```

Include in metrics for future estimation.

---

## Common Pitfalls to Avoid

❌ **Don't skip Phase 0** - 30 seconds can save 30 minutes
❌ **Don't skip root cause** - Fixing symptoms doesn't solve problems
❌ **Don't skip validation** - "Looks like it works" isn't enough
❌ **Don't skip rollback test** - Prove recovery strategy works
❌ **Don't over-engineer** - Simplest fix that addresses root cause
❌ **Don't batch commits** - One triage session = one commit
❌ **Don't forget time tracking** - Helps estimate future efforts

---

## Tips & Best Practices

### For Quick Triage (Phase 0)
✅ Check the obvious first (containers, logs, browser console)
✅ Assess severity honestly - not everything needs full triage
✅ Document your 30-second findings

### For Diagnosis (Phase 1)
✅ Capture exact error messages with timestamps
✅ Test related endpoints, not just the broken one
✅ Use Chrome DevTools extensively for frontend issues

### For Root Cause (Phase 2)
✅ Ask "why" 5 times to get to fundamental cause
✅ Map the full dependency chain
✅ Validate hypothesis explains ALL symptoms
✅ Consider alternative explanations

### For Planning (Phase 3)
✅ Be specific - exact files, line numbers, commands
✅ Include verification after each step
✅ Validate plan immediately with sequential thinking
✅ Think about rollback BEFORE implementing

### For Execution (Phase 4)
✅ Use fresh subagents to avoid context pollution
✅ Verify continuously, not just at the end
✅ Test rollback actually works
✅ Stop immediately on any failure

### For Documentation (Phase 5)
✅ Single session file is easier to review than many small files
✅ Write for future you (6 months later)
✅ Include time spent - helps with estimation
✅ Extract learnings - how to prevent recurrence

---

## Skill Metadata

**Name:** triage
**Version:** 1.1.0
**Author:** Kaelen
**Tags:** debugging, runtime-issues, systematic-fixing, validation, end-to-end
**Requires:** Chrome DevTools MCP, Docker, Git, Sequential Thinking MCP

**Changes from v1.0:**
- Added Phase 0 (Quick Triage) for efficiency
- Combined Phase 3+4 (Plan + Validation) to reduce redundancy
- Combined Phase 5+6 (Execute + Test) with continuous verification
- Single session document instead of 6 separate files
- Added rollback verification to execution phase
- Added decision gates at key transition points
- Added automatic time tracking throughout
- Added severity-based workflow guidance
- Reduced from 7 phases to 6 (more efficient)

**Estimated Time:**
- **P0 (Critical):** 60-90 minutes (full triage)
- **P1 (Major):** 30-60 minutes (streamlined)
- **P2 (Minor):** 15-30 minutes (quick fix)

**Success Rate Target:** 90%+ (issues should be fixed, not just documented)

**Next Version Ideas (v2.0):**
- Dedicated `/triage:*` slash commands
- Automated browser testing scripts
- Triage history/patterns dashboard
- Integration with issue tracking
- Parallel investigation for complex issues
