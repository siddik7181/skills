---
name: quality-pattern-review
description: Review current branch changes for code quality and adherence to established codebase patterns and conventions.
disable-model-invocation: true
---

## Context
- Current branch: !`git branch --show-current`
- Base branch: !`git remote show origin 2>/dev/null | grep 'HEAD branch' | awk '{print $NF}' || echo main`
- Changed files: !`git diff --name-only $(git merge-base HEAD $(git remote show origin 2>/dev/null | grep 'HEAD branch' | awk '{print $NF}' || echo main))`
- Diff summary: !`git diff --stat $(git merge-base HEAD $(git remote show origin 2>/dev/null | grep 'HEAD branch' | awk '{print $NF}' || echo main))`

## Instructions

1. Infer local conventions from nearby code and project docs.
2. Review changed code for quality and consistency with existing patterns.
3. Focus on maintainability, clarity, reuse of existing abstractions, and safe error handling.
4. Flag pattern drift only when it meaningfully affects consistency or future maintenance.

## Output format

```
Alignment Verdict: <Aligned|Mostly aligned|Needs alignment>

## Observed Local Patterns
- <pattern + supporting file reference>

## Must Fix
- <location, issue, concrete fix>

## Should Fix
- <location, issue, concrete fix>

## Suggestions
- <optional improvement>

## Strengths
- <what aligns well with the codebase>

Top Priorities:
1. <first>
2. <second>
3. <third>
```

Rules:
- Anchor findings in this repository's existing patterns.
- Use concrete file/function references.
- Avoid generic style advice without practical impact.
