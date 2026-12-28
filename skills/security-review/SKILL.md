---
name: security-review
description: Run a targeted security review of current branch changes and return prioritized, actionable findings.
disable-model-invocation: true
---

## Context
- Current branch: !`git branch --show-current`
- Base branch: !`git remote show origin 2>/dev/null | grep 'HEAD branch' | awk '{print $NF}' || echo main`
- Diff vs base: !`git diff --name-only $(git merge-base HEAD $(git remote show origin 2>/dev/null | grep 'HEAD branch' | awk '{print $NF}' || echo main))`

## Instructions

1. Review code changes with a security-first lens.
2. Focus on exploitable issues and data exposure risks.
3. Ignore style-only concerns unless they affect security.
4. Provide concrete file/function references and remediations.

## Output format

```
Overall Risk: <Low|Moderate|High|Critical>

## Critical/High Findings
- <finding with location, impact, fix>

## Medium/Low Findings
- <finding with location, impact, fix>

## Verified Controls
- <what appears correctly implemented>

## Top Priorities
1. <first fix>
2. <second fix>
3. <third fix>
```

Rules:
- Only report credible issues.
- If uncertain, mark as "Needs verification" and state missing evidence.
- Keep recommendations actionable and minimal.
