---
name: test-review
description: Review test coverage and reliability for changed behavior, then list must-add tests before merge.
disable-model-invocation: true
---

## Context
- Current branch: !`git branch --show-current`
- Base branch: !`git remote show origin 2>/dev/null | grep 'HEAD branch' | awk '{print $NF}' || echo main`
- Changed files: !`git diff --name-only $(git merge-base HEAD $(git remote show origin 2>/dev/null | grep 'HEAD branch' | awk '{print $NF}' || echo main))`

## Instructions

1. Identify behavior changes and corresponding test expectations.
2. Evaluate whether tests cover happy paths, edge cases, and failures.
3. Highlight flakiness or weak assertions.
4. Prioritize minimal tests that close high-risk gaps.

## Output format

```
Test Verdict: <Strong|Adequate|Needs work>

## Must-Add Before Merge
- <test case and why>

## Additional Follow-Ups
- <useful but non-blocking tests>

## Reliability Risks
- <flaky pattern or brittle setup>

Confidence After Fixes: <Low|Medium|High>
```

Rules:
- Focus on behavior-level confidence, not raw coverage percentages alone.
- Point to concrete files/functions when possible.
- Keep suggestions specific and implementation-ready.
