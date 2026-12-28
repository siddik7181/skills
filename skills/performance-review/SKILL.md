---
name: performance-review
description: Run a performance-focused review on branch changes to detect scalability and efficiency risks.
disable-model-invocation: true
---

## Context
- Current branch: !`git branch --show-current`
- Base branch: !`git remote show origin 2>/dev/null | grep 'HEAD branch' | awk '{print $NF}' || echo main`
- Diff summary: !`git diff --stat $(git merge-base HEAD $(git remote show origin 2>/dev/null | grep 'HEAD branch' | awk '{print $NF}' || echo main))`

## Instructions

1. Review changes for likely latency, throughput, memory, and query regressions.
2. Prioritize high-impact bottlenecks and unbounded work.
3. Call out assumptions when workload context is missing.

## Output format

```
Performance Risk: <Low|Moderate|High>

## Findings
- <severity> <location>: <issue, impact, fix>

## Quick Wins
- <small high-impact improvement>

## Validation Checklist
- <benchmark/load test to run>

Merge Readiness: <Ready|Ready with follow-ups|Needs changes>
```

Rules:
- Prefer evidence from changed code paths.
- Avoid micro-optimizations unless they are on hot paths.
- Include at least one concrete validation step per significant issue.
