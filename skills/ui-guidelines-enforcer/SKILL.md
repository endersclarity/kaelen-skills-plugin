---
name: ui-guidelines-enforcer
description: Automatically ensures new UI components conform to existing design patterns and guidelines by analyzing similar components in the codebase. This skill should be used when creating new UI components, building screens, or adding interface elements to maintain visual consistency across the application.
---

# UI Guidelines Enforcer

Ensures new UI components follow existing design patterns and maintain consistency with the established design system.

## Purpose

When building new UI components, this skill automatically:
1. Analyzes existing similar components to extract design patterns
2. References design documentation if available
3. Applies discovered patterns to new components
4. Ensures consistency in colors, spacing, typography, and structure

Primary goal: Maintain visual consistency without requiring manual pattern lookup.

## When to Use This Skill

Auto-activate when:
- User requests creating a new component (e.g., "Create a Button component", "Build a Card component")
- User asks to build a screen or feature with UI elements
- User mentions "component", "UI", "interface", "screen" in context of creation
- Keywords detected: "create", "build", "add" + UI-related terms

Do NOT activate when:
- Only reading/analyzing existing components
- Discussing design concepts without implementation
- Modifying non-UI code (logic, API, database)

## How to Use This Skill

### Step 1: Identify Component Type

Determine what type of component is being built:
- **Base UI component** (Button, Card, Badge, Input, Modal, etc.)
- **Domain-specific component** (MuscleCard, StatusBadge, ExerciseCard, etc.)
- **Layout component** (Navigation, Sidebar, Header, Footer, etc.)
- **Screen/Page** (Dashboard, Settings, Profile, etc.)

### Step 2: Analyze Existing Patterns

Execute the pattern analysis script to discover current design system:

```bash
python scripts/analyze_ui_patterns.py
```

The script returns JSON with:
- `design_tokens`: Brand colors, semantic colors, spacing scale, border radius patterns, typography
- `common_patterns`: Most frequently used Tailwind classes by category
- `component_structure`: How components are organized (ui/, fitness/, layout/, screens/)

**Parse the results** to understand:
- What colors are used for primary actions, backgrounds, text
- What spacing values are common (p-2, p-4, gap-3, etc.)
- What border radius values are used (rounded, rounded-lg, rounded-full)
- What text sizes and font weights are standard
- What component naming and organization patterns exist

### Step 3: Check for Design Documentation

Look for existing design documentation:
- `docs/ux-specification.md` - Comprehensive UX specification
- `docs/*design*.md` - Any design-related documents
- `README.md` - May contain design guidelines

If found, read relevant sections for:
- Component naming conventions
- Accessibility requirements
- Responsive design patterns
- Brand-specific guidelines

### Step 4: Find Similar Existing Components

Before building, search for similar existing components:

**For base UI components (Button, Card, etc.):**
```bash
# Check if similar component exists
ls components/ui/
```

**For domain components:**
```bash
# Check fitness/, layout/, or other domain folders
ls components/fitness/
ls components/layout/
```

If similar component exists, read it to understand:
- Props interface pattern
- Variant system (primary/secondary, sizes, etc.)
- Class name composition approach
- Accessibility patterns (aria-labels, keyboard handlers)
- TypeScript typing conventions

### Step 5: Build Component Following Patterns

Apply discovered patterns when building the new component:

**Component Structure Pattern:**
```typescript
import React from 'react';

export interface [ComponentName]Props {
  variant?: 'primary' | 'secondary'; // Follow existing variant patterns
  size?: 'sm' | 'md' | 'lg';         // Use discovered size scale
  disabled?: boolean;
  className?: string;                 // Allow className override
  ariaLabel?: string;                 // Include accessibility
  children: React.ReactNode;
}

const variantClasses = {
  // Use discovered brand colors
  primary: 'bg-brand-cyan text-white hover:bg-brand-cyan/90',
  secondary: 'bg-brand-surface text-white hover:bg-white/10',
};

const sizeClasses = {
  // Use discovered spacing patterns
  sm: 'px-3 py-1.5 text-sm',
  md: 'px-4 py-2 text-base',
  lg: 'px-6 py-3 text-lg',
};

export const [ComponentName]: React.FC<[ComponentName]Props> = ({
  variant = 'primary',
  size = 'md',
  disabled = false,
  className = '',
  ariaLabel,
  children,
}) => {
  // Use discovered border radius, transitions, focus styles
  const baseClasses = 'rounded-lg font-medium transition-all duration-300 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-brand-cyan disabled:opacity-50 disabled:cursor-not-allowed';

  const classes = `${baseClasses} ${variantClasses[variant]} ${sizeClasses[size]} ${className}`;

  return (
    <div className={classes} aria-label={ariaLabel}>
      {children}
    </div>
  );
};
```

**Apply These Specific Patterns:**

1. **Colors:**
   - Primary accent: `brand-cyan` or similar brand color
   - Backgrounds: `brand-dark`, `brand-surface`
   - Borders: `brand-muted` or `white/10`
   - Semantic: `green-*` (success), `blue-*` (info), `amber-*` (warning), `red-*` (error)

2. **Spacing:**
   - Follow discovered spacing scale (common: p-2, p-4, p-6, gap-2, gap-3, gap-4)
   - Consistent padding across similar components

3. **Border Radius:**
   - Use discovered patterns (common: `rounded`, `rounded-lg`, `rounded-full`)
   - Match similar component types

4. **Typography:**
   - Text sizes: `text-xs`, `text-sm`, `text-base`, `text-lg`, `text-xl`
   - Font weights: `font-medium`, `font-bold`
   - Maintain hierarchy

5. **Accessibility:**
   - Include `aria-label` prop when needed
   - Add `role="button"` + `tabIndex={0}` for clickable non-buttons
   - Keyboard handlers (Enter/Space support)
   - Focus visible styles: `focus-visible:ring-2 focus-visible:ring-[brand-color]`

6. **Component Organization:**
   - Base components → `components/ui/`
   - Domain components → `components/[domain]/` (e.g., `fitness/`, `layout/`)
   - Screens → `components/screens/`
   - Loading states → `components/loading/`

### Step 6: Verify Consistency

After building, mentally check:
- ✓ Uses brand colors from analysis
- ✓ Spacing matches existing patterns
- ✓ Border radius consistent with similar components
- ✓ Typography follows hierarchy
- ✓ Accessibility props included
- ✓ Component structure matches existing patterns
- ✓ File placed in correct directory

### Step 7: Inform User

Provide brief summary:
```
✓ Created [ComponentName] following existing design patterns:
  - Colors: [brand colors used]
  - Spacing: [spacing pattern]
  - Accessibility: [what was included]
  - Location: components/[directory]/[ComponentName].tsx
```

## Key Principles

1. **Consistency Over Novelty** - Match existing patterns, don't invent new ones
2. **Analyze Before Building** - Always run analysis script first
3. **Look for Similar Examples** - Find and reference similar existing components
4. **Maintain Accessibility** - Include WCAG-compliant patterns from existing components
5. **Follow Directory Structure** - Place components in correct folder based on purpose
6. **Preserve Class Composition** - Use same pattern for combining classes (baseClasses + variant + size + custom)

## Bundled Resources

### scripts/analyze_ui_patterns.py

Python script that scans the codebase and extracts design patterns:
- Finds `components/` directory
- Analyzes all `.tsx` files (excluding stories/tests)
- Extracts Tailwind classes
- Categorizes by type (colors, spacing, sizing, etc.)
- Returns most common patterns as JSON

Execute this FIRST before building any new component to understand current design system.

## Example Workflows

### Example 1: Creating a Badge Component

**User**: "Create a StatusChip component for showing priority levels"

**Actions**:
1. Run `python scripts/analyze_ui_patterns.py`
2. Discover: brand colors, rounded-full pattern, text-xs/sm common, semantic colors used
3. Check for existing: Find `components/ui/Badge.tsx`
4. Read Badge component → understand variant pattern
5. Build StatusChip following same patterns:
   - Same prop interface style
   - Similar variant system (using semantic colors)
   - Same sizing approach
   - Same rounded-full borders
   - Same accessibility patterns
6. Place in `components/ui/StatusChip.tsx`

### Example 2: Creating a Domain Component

**User**: "Build a WorkoutCard component for displaying workout summaries"

**Actions**:
1. Run analysis script → discover patterns
2. Check `components/fitness/` for similar cards
3. Find MuscleCard, ExerciseRecommendationCard
4. Extract patterns:
   - bg-brand-surface backgrounds
   - p-3/p-4 padding
   - rounded-lg borders
   - transition-colors duration-300
   - hover states using bg-white/5
5. Build WorkoutCard matching these patterns
6. Place in `components/fitness/WorkoutCard.tsx`

### Example 3: Building a Screen

**User**: "Create a Settings screen"

**Actions**:
1. Run analysis → discover layout patterns
2. Check `components/screens/RecoveryDashboard.tsx` as reference
3. Note patterns:
   - Uses layout components (TopNav, BottomNav)
   - Loading states with SkeletonScreen
   - Error handling with ErrorBanner
   - Proper TypeScript interfaces
4. Build Settings screen following same structure
5. Place in `components/screens/SettingsScreen.tsx`

## Notes

- This skill does NOT modify existing components - only ensures NEW components follow patterns
- If conflicting patterns found (inconsistency in codebase), choose most common one
- Always prioritize accessibility - if existing components lack it, add it to new ones
- Script requires Python 3.6+ (standard library only, no external dependencies)
