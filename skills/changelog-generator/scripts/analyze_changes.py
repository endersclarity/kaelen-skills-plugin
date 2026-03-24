#!/usr/bin/env python3
"""
Analyzes git changes to determine if they warrant a changelog entry.
Returns JSON with change details or empty if changes aren't meaningful.
"""

import subprocess
import json
import sys
from pathlib import Path

def run_git_command(cmd):
    """Run a git command and return output."""
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError:
        return ""

def get_changed_files():
    """Get list of changed files since last commit."""
    # Check uncommitted changes
    uncommitted = run_git_command(["git", "diff", "--name-only", "HEAD"])
    # Check last commit
    last_commit = run_git_command(["git", "diff", "--name-only", "HEAD~1", "HEAD"])

    files = set()
    if uncommitted:
        files.update(uncommitted.split('\n'))
    if last_commit:
        files.update(last_commit.split('\n'))

    return list(files)

def get_last_commit_info():
    """Get information about the last commit."""
    commit_hash = run_git_command(["git", "rev-parse", "--short", "HEAD"])
    commit_msg = run_git_command(["git", "log", "-1", "--pretty=%B"])
    commit_author = run_git_command(["git", "log", "-1", "--pretty=%an"])
    commit_date = run_git_command(["git", "log", "-1", "--pretty=%ai"])

    return {
        "hash": commit_hash,
        "message": commit_msg,
        "author": commit_author,
        "date": commit_date
    }

def is_meaningful_file(filepath):
    """Determine if file change is meaningful for changelog."""
    path = Path(filepath)

    # Code files are meaningful
    code_extensions = {'.ts', '.tsx', '.js', '.jsx', '.py', '.rb', '.java',
                      '.go', '.rs', '.c', '.cpp', '.h', '.hpp', '.cs', '.php'}
    if path.suffix in code_extensions:
        return True

    # Config files that affect behavior
    config_files = {'package.json', 'requirements.txt', 'Cargo.toml',
                   'go.mod', 'pom.xml', 'build.gradle', 'tsconfig.json'}
    if path.name in config_files:
        return True

    # Documentation files are not meaningful
    doc_extensions = {'.md', '.txt', '.rst', '.adoc'}
    if path.suffix in doc_extensions:
        return False

    # Default: if we're unsure, consider it meaningful
    return True

def analyze():
    """Analyze changes and return JSON result."""
    changed_files = get_changed_files()

    if not changed_files:
        # No changes detected
        print(json.dumps({"meaningful": False, "reason": "no_changes"}))
        return

    # Filter for meaningful files
    meaningful_files = [f for f in changed_files if is_meaningful_file(f)]

    if not meaningful_files:
        # Only docs/trivial changes
        print(json.dumps({
            "meaningful": False,
            "reason": "docs_only",
            "files": changed_files
        }))
        return

    # Get commit info
    commit_info = get_last_commit_info()

    # Determine context type from commit message
    context_type = "Change"
    msg_lower = commit_info["message"].lower()
    if msg_lower.startswith("feat:") or "feature" in msg_lower:
        context_type = "Feature"
    elif msg_lower.startswith("fix:") or "bug" in msg_lower:
        context_type = "Fix"
    elif msg_lower.startswith("refactor:") or "refactor" in msg_lower:
        context_type = "Refactor"
    elif "openspec" in msg_lower or "proposal" in msg_lower:
        context_type = "OpenSpec"
    elif msg_lower.startswith("perf:") or "performance" in msg_lower:
        context_type = "Performance"
    elif msg_lower.startswith("security:") or "security" in msg_lower:
        context_type = "Security"

    # Return meaningful change data
    print(json.dumps({
        "meaningful": True,
        "context_type": context_type,
        "files": meaningful_files,
        "commit": commit_info
    }, indent=2))

if __name__ == "__main__":
    analyze()
