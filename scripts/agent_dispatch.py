#!/usr/bin/env python3
"""Reviewed task dispatcher for GitHub Actions.

This script deliberately exposes a small allowlist instead of arbitrary shell
execution. Each task writes a JSON report that can be uploaded as an artifact.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import platform
import subprocess
import sys
from pathlib import Path
from typing import Any

ALLOWED_TASKS = ("health-check", "repo-audit", "validate-workflows")


def run_git(*args: str) -> dict[str, Any]:
    """Run a read-only git command and return a normalized result."""
    proc = subprocess.run(
        ["git", *args],
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    return {
        "command": ["git", *args],
        "returncode": proc.returncode,
        "stdout": proc.stdout.strip(),
        "stderr": proc.stderr.strip(),
    }


def health_check(root: Path) -> dict[str, Any]:
    return {
        "task": "health-check",
        "cwd": str(root),
        "python": sys.version,
        "platform": platform.platform(),
        "runner_name": os.getenv("RUNNER_NAME"),
        "runner_os": os.getenv("RUNNER_OS"),
        "github_run_id": os.getenv("GITHUB_RUN_ID"),
        "git_head": run_git("rev-parse", "HEAD"),
        "git_status": run_git("status", "--short"),
    }


def repo_audit(root: Path) -> dict[str, Any]:
    files: list[dict[str, Any]] = []
    total_bytes = 0
    ignored_dirs = {".git", ".venv", "venv", "node_modules", "__pycache__"}

    for path in sorted(root.rglob("*")):
        if any(part in ignored_dirs for part in path.parts):
            continue
        if not path.is_file():
            continue
        size = path.stat().st_size
        total_bytes += size
        files.append({"path": str(path.relative_to(root)), "bytes": size})

    largest = sorted(files, key=lambda item: item["bytes"], reverse=True)[:20]
    return {
        "task": "repo-audit",
        "file_count": len(files),
        "total_bytes": total_bytes,
        "largest_files": largest,
        "oversized_files_over_10mb": [
            item for item in files if item["bytes"] > 10 * 1024 * 1024
        ],
        "git_status": run_git("status", "--short"),
    }


def validate_workflows(root: Path) -> dict[str, Any]:
    workflow_dir = root / ".github" / "workflows"
    workflow_files = sorted(
        [*workflow_dir.glob("*.yml"), *workflow_dir.glob("*.yaml")]
    ) if workflow_dir.exists() else []

    checks: list[dict[str, Any]] = []
    for path in workflow_files:
        text = path.read_text(encoding="utf-8")
        checks.append(
            {
                "path": str(path.relative_to(root)),
                "has_name": "name:" in text,
                "has_trigger": "on:" in text,
                "has_jobs": "jobs:" in text,
                "contains_tab": "\t" in text,
                "line_count": len(text.splitlines()),
            }
        )

    diff_check = run_git("diff", "--check")
    valid = bool(workflow_files) and all(
        check["has_name"]
        and check["has_trigger"]
        and check["has_jobs"]
        and not check["contains_tab"]
        for check in checks
    ) and diff_check["returncode"] == 0

    return {
        "task": "validate-workflows",
        "valid": valid,
        "workflow_count": len(workflow_files),
        "checks": checks,
        "git_diff_check": diff_check,
    }


def build_report(task: str, root: Path) -> dict[str, Any]:
    handlers = {
        "health-check": health_check,
        "repo-audit": repo_audit,
        "validate-workflows": validate_workflows,
    }
    payload = handlers[task](root)
    return {
        "schema_version": "1.0",
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "repository": os.getenv("GITHUB_REPOSITORY"),
        "ref": os.getenv("GITHUB_REF"),
        "sha": os.getenv("GITHUB_SHA"),
        "result": payload,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--task", required=True, choices=ALLOWED_TASKS)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    root = Path.cwd().resolve()
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)

    report = build_report(args.task, root)
    output.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(json.dumps(report, ensure_ascii=False, indent=2))

    if args.task == "validate-workflows" and not report["result"]["valid"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
