#!/usr/bin/env python3
"""
Analyzes existing UI components to extract design patterns.
Returns JSON with discovered design tokens and patterns.
"""

import os
import json
import re
from pathlib import Path
from collections import Counter

def find_components_dir():
    """Find the components directory in the project."""
    # Start from current directory and search up for components folder
    current = Path.cwd()
    for _ in range(5):  # Search up 5 levels max
        components_path = current / "components"
        if components_path.exists():
            return components_path
        current = current.parent
    return None

def extract_tailwind_classes(content):
    """Extract Tailwind classes from component content."""
    # Match className="..." or className={`...`}
    class_pattern = r'className\s*=\s*["{`]([^"`}]+)["`}]'
    matches = re.findall(class_pattern, content)

    all_classes = []
    for match in matches:
        # Split on spaces and template literal syntax
        classes = re.split(r'\s+|\$\{[^}]+\}', match)
        all_classes.extend([c.strip() for c in classes if c.strip()])

    return all_classes

def analyze_component_file(file_path):
    """Analyze a single component file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            return extract_tailwind_classes(content)
    except Exception as e:
        return []

def categorize_classes(classes):
    """Categorize Tailwind classes by type."""
    categories = {
        'colors': [],
        'spacing': [],
        'sizing': [],
        'borders': [],
        'typography': [],
        'layout': [],
        'effects': [],
        'other': []
    }

    for cls in classes:
        if any(x in cls for x in ['bg-', 'text-', 'border-', 'ring-', 'from-', 'to-', 'via-']):
            categories['colors'].append(cls)
        elif any(x in cls for x in ['p-', 'px-', 'py-', 'pt-', 'pb-', 'pl-', 'pr-', 'm-', 'mx-', 'my-', 'mt-', 'mb-', 'ml-', 'mr-', 'gap-', 'space-']):
            categories['spacing'].append(cls)
        elif any(x in cls for x in ['w-', 'h-', 'min-w-', 'min-h-', 'max-w-', 'max-h-']):
            categories['sizing'].append(cls)
        elif any(x in cls for x in ['rounded', 'border']):
            categories['borders'].append(cls)
        elif any(x in cls for x in ['text-', 'font-', 'leading-', 'tracking-', 'uppercase', 'lowercase', 'capitalize']):
            categories['typography'].append(cls)
        elif any(x in cls for x in ['flex', 'grid', 'block', 'inline', 'hidden', 'absolute', 'relative', 'fixed', 'sticky']):
            categories['layout'].append(cls)
        elif any(x in cls for x in ['shadow', 'opacity', 'transition', 'duration', 'hover:', 'focus:', 'active:']):
            categories['effects'].append(cls)
        else:
            categories['other'].append(cls)

    return categories

def get_most_common(items, n=10):
    """Get most common items from list."""
    counter = Counter(items)
    return [item for item, count in counter.most_common(n)]

def analyze_ui_patterns():
    """Main analysis function."""
    components_dir = find_components_dir()

    if not components_dir:
        return {
            "error": "Components directory not found",
            "patterns": {}
        }

    # Collect all classes from all component files
    all_classes = []
    component_files = list(components_dir.rglob("*.tsx"))

    for file_path in component_files:
        # Skip story files and test files
        if '.stories.' in str(file_path) or '.test.' in str(file_path):
            continue
        classes = analyze_component_file(file_path)
        all_classes.extend(classes)

    # Categorize all classes
    categorized = categorize_classes(all_classes)

    # Get most common patterns in each category
    patterns = {
        category: get_most_common(classes, 15)
        for category, classes in categorized.items()
        if classes
    }

    # Extract specific design tokens
    design_tokens = {
        "brand_colors": [c for c in patterns.get('colors', []) if 'brand-' in c],
        "semantic_colors": [c for c in patterns.get('colors', []) if any(x in c for x in ['green-', 'blue-', 'amber-', 'red-', 'yellow-'])],
        "spacing_scale": sorted(set([c for c in patterns.get('spacing', []) if re.match(r'[pm][xylrtb]?-\d+', c)])),
        "border_radius": [c for c in patterns.get('borders', []) if 'rounded' in c],
        "text_sizes": [c for c in patterns.get('typography', []) if c.startswith('text-')],
        "font_weights": [c for c in patterns.get('typography', []) if c.startswith('font-')],
    }

    # Component structure analysis
    component_structure = {
        "ui_components": len(list((components_dir / "ui").glob("*.tsx"))) if (components_dir / "ui").exists() else 0,
        "fitness_components": len(list((components_dir / "fitness").glob("*.tsx"))) if (components_dir / "fitness").exists() else 0,
        "layout_components": len(list((components_dir / "layout").glob("*.tsx"))) if (components_dir / "layout").exists() else 0,
        "screen_components": len(list((components_dir / "screens").glob("*.tsx"))) if (components_dir / "screens").exists() else 0,
    }

    return {
        "success": True,
        "analyzed_files": len(component_files),
        "total_classes": len(all_classes),
        "design_tokens": design_tokens,
        "common_patterns": patterns,
        "component_structure": component_structure
    }

if __name__ == "__main__":
    result = analyze_ui_patterns()
    print(json.dumps(result, indent=2))
