# Pull Request Rules

This document defines the governance rules for creating and reviewing pull requests.

These rules support the AI-first PR workflow used in this repository.

---

## 1. Branch Naming Rules

Branches must follow the format:

<type>/<ticket-id>-short-description

Allowed types:
- feature
- fix
- hotfix
- refactor
- perf
- chore

Examples:

feature/CNC-123-spindle-tool-fallback  
fix/IOT-88-kafka-retry  
refactor/API-45-athena-query-cleanup

---

## 2. PR Title Rules

PR titles must follow the format:

[TYPE] TicketID – Short description

Examples:

[FEATURE] CNC-123 – Add spindle tool fallback logic  
[FIX] IOT-88 – Resolve Kafka retry failure  

Avoid vague titles such as:
- Update code
- Changes
- Fix bug

---

## 3. PR Description Requirements

Every PR must contain the following sections.

## Problem
Describe the issue or requirement.

## Root Cause
Explain why the issue occurred (if applicable).

## Solution
Explain the implemented approach.

## Impact
List services/modules affected.

## Risk Level
Low / Medium / High

## Test Evidence
Provide test results, logs, or screenshots.

## Rollback Plan
Explain how the change can be reverted safely.

---

## 4. PR Size Guidelines

To maintain review quality:

Preferred:
≤ 400 lines changed

Maximum:
≤ 800 lines

Large changes must be split into multiple PRs.

---

## 5. Commit Message Rules

Commit messages must follow:

<type>: short description

Examples:

fix: correct timezone handling  
feature: add tool prefetch mapper  
refactor: optimize kafka batching

Avoid:
- update
- changes
- final fix

---

## 6. Code Quality Requirements

Before creating a PR:

- Code compiles or runs successfully
- No debug print statements
- Proper logging levels used
- No credentials or secrets in code
- Error handling implemented

---

## 7. Testing Requirements

Each PR must include at least one of the following:

- Unit tests
- Integration tests
- Manual validation logs
- Test evidence for data pipeline changes

---

## 8. Review Requirements

- Minimum one reviewer approval required
- Author cannot approve their own PR
- All AI review comments must be resolved or acknowledged

---

## 9. Merge Conditions

PRs can be merged only when:

- Title format is correct
- Description template is completed
- Required approvals are obtained
- No unresolved blocking comments exist

---

## 10. Exception Policy

Exceptions are allowed only for:

- Emergency production fixes
- Rollback patches
- Critical infrastructure restoration

Exceptions must be documented in the PR description.