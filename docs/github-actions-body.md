# GitHub Actions External Body

This document describes the first reviewed GitHub Actions execution loop for the project.

## Goal

Provide a small, auditable execution surface that can be called from GitHub Actions without exposing arbitrary shell access.

## Current loop

```text
Chat or Codex decision
  -> GitHub workflow dispatch / pull-request CI
  -> allowlisted Python dispatcher
  -> JSON execution report
  -> uploaded workflow artifact
  -> logs and artifact reviewed in GitHub
```

## Workflows

### `Agent Actions CI`

Runs automatically on relevant pull requests and on pushes to the bootstrap branch. It executes three read-only tasks on a GitHub-hosted runner:

- `health-check`
- `repo-audit`
- `validate-workflows`

Each matrix job uploads a JSON artifact.

### `Agent Dispatch`

Runs manually with two inputs:

- task: one of the reviewed allowlisted tasks
- runner target: `github-hosted` or `self-hosted`

The default target is GitHub-hosted so the loop can be tested before a local runner is registered.

## Safety properties

- No arbitrary command input is accepted.
- The dispatcher exposes a fixed task allowlist.
- Current tasks are read-only.
- Every execution writes a structured JSON report.
- Reports are uploaded as artifacts with limited retention.
- Workflow permissions are limited to `contents: read`.

## Self-hosted runner handoff

Registering a self-hosted runner requires a short-lived registration token generated in GitHub repository settings. That token must be handled locally and should never be committed.

After registration, choose `self-hosted` in the manual `Agent Dispatch` workflow. The same allowlisted dispatcher will run on the local machine and return its report through GitHub Actions.

## Next controlled extensions

Future tasks should remain explicit and reviewable, for example:

- workspace inspection
- dry-run patch preparation
- approved test or build commands
- diff and artifact verification
- work-order journal output

Write-capable tasks should require a separate review gate and should not be added to the read-only dispatcher silently.
