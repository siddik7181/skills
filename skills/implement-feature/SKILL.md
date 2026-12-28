---
name: implement-feature
description: Research-first, clean, no-regression procedure for implementing or significantly changing a feature in opal-app (research, design, step-by-step pure commits, RDE + ATR test on video, report with sources). Use whenever you implement a feature or make a significant change.
---

# Implement a Feature: Research-First, Clean, No-Regression

Follow every phase below in order whenever you implement or significantly change a feature. Don't skip the research phase. If web research isn't available, say so plainly instead of skipping it without a word.

## Non-negotiables

- **DRY, SOLID, KISS** (plus YAGNI as the guard against over-engineering).
- **Design patterns** from <https://refactoring.guru/design-patterns>, used only where they remove real complexity.
- **Performance-optimized** and **memory-optimized** by design, not as an afterthought.
- **No regressions, no new bugs.** Existing behaviour stays intact unless the change is intended.
- **Architecture fit.** Respect the existing layering and conventions, and choose the best architectural option, not just the quickest.
- **Reviewable history.** Commit step by step, one change type per commit (feat by feat, fix by fix, refactor by refactor). Every commit is pure, and the branch never fixes or refactors its own commits with new commits.
- **Minimal comments, meaningful logs, meaningful tests.** No noise comments, no log spam, no tests that can't fail.
- **Tested on an RDE with ATR, on video.** Every change is exercised on an RDE with ATR and the run is recorded. Whatever the run finds gets fixed and re-tested before you report (Phase 6b).

## When Claude Code runs this (local Mac)

The RDE, ATR and video steps are for Mark. Claude Code:

- Works on the branch or a worktree in the local checkout. It doesn't ask where and never uses an RDE (overrides Phase 0).
- Doesn't run lint, typecheck or tests (overrides Phase 1.6 and Phase 6.2). It verifies by tracing the code flow end to end instead: every caller, every branch, the failure paths and each commit on its own. It still writes the tests the change needs, and CI runs them.
- Skips Phase 6b and the video parts of Phase 7. The report says the change was verified by tracing.

---

## Phase 0: Where to work and where to test

- **Code:** for opal-app, the code changes happen either on the RDE (opal-app-rde-runner) or in the local Mac checkout (`/Users/abu.siddik/codes/opal-app-localdev/opal-app`). Before changing any code, ask the user with a structured question which one to use, unless they already said so in this conversation. Never assume.
- **Testing always happens on an RDE with ATR**, wherever the code was written. Local unit tests and typechecks are part of the work, but they never replace the RDE run. If no RDE is attached in this conversation, ask which one to use; never take over a running machine on your own.
- Code written on the Mac reaches the RDE as patches (`git format-patch`, then tar, gzip and base64; check the sha256 and `git am` on a branch fetched from `origin pull/<n>/head`) or as a pushed branch.
- **Record every test run as video** (Phase 6b).

## Phase 1: Understand

1. Restate the feature: goal, acceptance criteria, non-goals, constraints. If anything is ambiguous, ask the user with structured questions before you write code.
2. Read the repo's conventions first: AGENTS.md, CLAUDE.md, CONTRIBUTING, README, lint, formatter and tsconfig (or equivalent) settings, folder structure, commit convention (`git log`, commitlint config), logger and test setup.
3. Find the 1–3 most similar existing features and mirror their structure, naming and patterns.
4. Map the blast radius. Search for every caller and usage of the code you'll touch (`rg`), plus related types, tests, API contracts and DB schema.
5. Find existing utilities, hooks, components, services and types to reuse. DRY starts with reuse.
6. Record a baseline: run lint, typecheck and the relevant tests **before** changing anything, and note the pre-existing failures.

## Phase 2: Research online (mandatory, at least 5 and ideally 5–10 sources)

1. Consult **at least 5 (target 5–10) distinct, credible sources** before choosing an approach. Mix these kinds:
   - Official docs for the frameworks and libraries involved, **matching the versions in the repo's lockfile**
   - refactoring.guru (patterns, code smells, refactorings)
   - Martin Fowler, web.dev or MDN (frontend), and engineering blogs from reputable companies
   - Well-known open-source implementations on GitHub that solve the same problem
   - GitHub issues and discussions or changelogs for known pitfalls, bugs and breaking changes
   - Stack Overflow only as supporting evidence, never as the sole basis
2. Prefer sources from the last 2–3 years unless the source is canonical (for example the GoF patterns or the SOLID papers).
3. Produce **2–4 candidate approaches** and compare them in a table:

| Approach | Pattern(s) | Complexity | Time/space (Big-O) | Memory impact | Regression risk | Architecture fit | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |

4. **Choose one and justify it.** Tie-break rule: the simplest approach that fully meets the requirements wins (KISS over cleverness).

## Phase 3: Design

### SOLID, DRY, KISS checklist

- **SRP:** each module, class or function has exactly one reason to change.
- **OCP:** extend behaviour by adding code (a new strategy, handler or registry entry), not by editing switch or if chains spread across files.
- **LSP:** subtypes and implementations honour the full contract. No "not implemented" overrides and no stricter preconditions.
- **ISP:** small, focused interfaces and props. No god-interfaces.
- **DIP:** depend on abstractions and inject dependencies, which makes the code testable and swappable.
- **DRY:** keep one source of truth for each piece of knowledge (constants, types, validation, business rules). Apply the rule of three: don't abstract on the first duplication, because a wrong abstraction costs more than duplication.
- **KISS/YAGNI:** no speculative generality, no unused parameters or hooks "for later", and composition over deep inheritance.

### Pattern selection guide (refactoring.guru)

| Problem you see | Pattern |
| --- | --- |
| if/switch on type to pick behaviour | Strategy, or Replace Conditional with Polymorphism |
| Behaviour depends on lifecycle or state | State |
| Hide concrete class creation | Factory Method |
| Families of related objects | Abstract Factory |
| Object with many optional parameters | Builder |
| Clone preconfigured objects | Prototype |
| One shared instance | Singleton (avoid; prefer DI or a module-scoped instance) |
| Wrap an incompatible or third-party API | Adapter |
| Two independent dimensions of variation | Bridge |
| Tree or part-whole structures | Composite |
| Add caching, logging or retries without modifying code | Decorator |
| Simple entry point to a complex subsystem | Facade |
| Many similar objects using too much memory | Flyweight |
| Lazy loading, caching or access control | Proxy |
| Middleware or handler pipeline | Chain of Responsibility |
| Queue, undo, retry or log actions | Command |
| Traverse without exposing internals | Iterator |
| Many components talking to each other | Mediator |
| Snapshot and undo | Memento |
| Notify subscribers of events | Observer |
| Fixed algorithm with varying steps | Template Method |
| New operations over a stable object structure | Visitor |

Name each pattern you used and where, in code comments only when that's non-obvious, and always in the summary or PR description.

### Architecture

- Follow the existing layering (for example UI → hooks/services → API clients → data). Never skip layers or create circular dependencies.
- Keep side effects at the edges and pure logic in the core.
- Use strict types: no `any` or untyped dicts at boundaries. Validate input at system boundaries.
- Keep API, schema and event changes backward compatible. Make migrations reversible. Put risky changes behind a feature flag.

## Phase 4: Performance and memory

- Pick the right data structures and algorithms (Map/Set for lookups, no nested loops over large collections, no N+1 queries).
- Batch and parallelize independent I/O (`Promise.all`, `asyncio.gather`) with concurrency limits. Use pagination or streaming instead of loading everything into memory.
- Caches must be bounded (size and TTL) and have a clear invalidation strategy.
- Release resources: unsubscribe listeners, clear timers and intervals, abort in-flight requests (AbortController), and close files, streams and connections. Don't let closures or global maps retain large objects.
- Frontend: avoid unnecessary re-renders (stable references, memoize where it's measurably useful), virtualize long lists, lazy-load and code-split heavy modules, debounce or throttle high-frequency events, avoid layout thrashing.
- Backend: add indexes for new query patterns, never block the event loop with synchronous I/O, and set timeouts and retries with exponential backoff.
- Measure, don't guess. Profile before and after when you make a performance claim. Avoid obvious inefficiencies, but don't micro-optimize without data.

## Phase 5: Implement

- Reuse before you create. Never copy and paste logic.
- Use guard clauses and early returns, small functions, intention-revealing names and named constants (no magic numbers), and no boolean-flag parameters that switch behaviour.
- Handle errors explicitly: no swallowed exceptions, meaningful typed errors, and graceful degradation on user-facing paths.
- Leave no dead code, commented-out code, stray console.log or print calls, or TODOs without a ticket.
- Keep strict scope discipline: don't touch unrelated code (the biggest source of regressions).
- Security: sanitize and validate input, keep secrets out of code and logs, and apply least privilege.

### Commits: step by step, one type per commit

Commit as you go, one logical change at a time, so a human can review the history commit by commit. Never dump everything into one commit at the end.

- **One type per commit.** Use Conventional Commits types: `feat`, `fix`, `refactor`, `perf`, `test`, `docs`, `style`, `build`, `ci`, `chore`. If the summary needs "and", it is two commits.
- **Message format:** `type(scope): imperative summary` (72 characters or fewer), e.g. `refactor(tabs): extract eviction policy into strategy`. The repo's own convention wins (ticket-key prefix such as `OPAL-1234`, commitlint rules). The body explains *why*, not *what*. Mark breaking changes with `!` or a `BREAKING CHANGE:` footer.
- **Order:** preparatory `refactor` commits (no behaviour change) first, then the `feat` or `fix` that builds on them, then `docs` or `chore`. Formatting-only changes and file moves or renames always get their own commit so they don't hide real diffs.
- **Tests travel with their code.** Tests covering a feat or fix go in that same commit. Use a separate `test` commit only for test-only changes (for example, covering existing untested code).
- **Every commit stands alone:** it builds and passes lint, typecheck and the relevant tests, so the history stays bisectable and any commit can be reverted cleanly.
- **Stage deliberately:** use `git add -p` and review `git diff --staged` before every commit. Nothing unrelated, no debug leftovers.
- **New commit or fixup:** a new `fix:`, `refactor:` or `perf:` commit only touches code that existed before this branch. A change to code this branch added is folded into the commit that added it (see "Branch hygiene" below).

### Branch hygiene: pure commits, a pure branch

A branch never fixes or refactors itself. Each commit is one clean, self-contained change, and `git log <base>..HEAD` must read as a story a reviewer can follow commit by commit.

- **A later change to code an earlier commit on this branch introduced** (a bug fix, review feedback, a rename, a refactor, a missed test) goes into that commit, never into a new `fix:` or `refactor:` commit:
  1. `git commit --fixup=<sha-of-target-commit>`
  2. `GIT_SEQUENCE_EDITOR=: git rebase -i --autosquash <base>` (non-interactive autosquash)
  3. Re-run lint, typecheck and tests on the rewritten history, then `git push --force-with-lease`.
- If one change touches code from several earlier commits, split it with `git add -p` into one fixup per target commit.
- **A genuinely new change** (a new feat, or a fix, refactor or perf to code that existed before this branch) gets its own new, correctly typed commit.
- Before every push, check `git log --oneline <base>..HEAD`. There must be no "fix typo", "address review", "WIP", "oops" or self-revert commits, and no commit that undoes or reshapes an earlier commit on the same branch.
- Only rewrite history on the user's own branches. Never force-push shared or protected branches.

### Comments: few, and only the "why"

- Default to no comment. Names, types and small functions say *what*. A comment is only for *why*: a business rule, a non-obvious constraint, a workaround (with an issue or ticket link), a performance trade-off, or a pattern whose use isn't obvious.
- Never write comments that restate the code (`// set loading to true`), narrate the change (`// added for OPAL-123`, `// updated logic`, `// new helper`), add section banners, keep commented-out code, repeat names and types in JSDoc or docstrings, or explain things in a chatty, AI-style voice.
- Write docstrings on public or exported APIs only where the repo's convention uses them, and keep them short.
- Update or delete a comment in the same commit that makes it stale.

### Logs: meaningful, structured, safe

- Use the repo's existing logger and its conventions. Never use raw `console.log` or `print`.
- Log where it helps someone debug production: boundaries (external calls, IPC, and job or queue start, end and failure), state transitions, retries, fallbacks and unexpected branches. Don't log in hot loops, render paths or per-item iterations; throttle or aggregate instead.
- Choose the level deliberately:
  - `error`: the operation failed and needs attention. Include the error object and stack.
  - `warn`: degraded but recovered (a fallback, a retry, a limit hit).
  - `info`: rare, significant lifecycle or business events.
  - `debug`: developer detail.
- Use a static message plus structured context, not string concatenation: `logger.warn('tab eviction fallback', { tabId, reason, idleMs })`. Each log answers what happened, to which entity, and the outcome or reason. If nobody would search for it or act on it, don't log it.
- Log an error once, where it's handled. Don't log and rethrow at every layer.
- Never log secrets, tokens, cookies, PII, or full request or response payloads.

## Phase 6: Prove there are no regressions and no new bugs

1. Add or update tests (see "Meaningful tests" below): unit tests for new logic (happy path plus edge cases: empty, null, huge, unicode, concurrent, error, timeout), integration tests at boundaries, and e2e or browser tests where user flows change.
2. Re-run lint, typecheck and all relevant tests, then compare against the Phase 1 baseline. Allow **zero new failures and zero new warnings**.
3. Re-check every caller of a changed function or signature (`rg`). Update all call sites or keep the change backward compatible.
4. Verify the feature works in a running environment on the RDE with ATR, on video (Phase 6b), not just in unit tests.
5. Self-review the full diff, commit by commit, as a skeptical senior reviewer. Look for off-by-one errors, null and undefined handling, async races, missing `await`, unhandled rejections, leaks, error paths, accessibility and i18n, plus noise comments, logs that lack context, mixed-type commits and commits that fix the branch's own earlier commits.

### Meaningful tests, not coverage padding

- Test behaviour through the public interface, not implementation details (private functions, internal state, call order).
- Name tests after the behaviour, e.g. `evicts the least-recently-used tab when the limit is exceeded`, not `test eviction 2`.
- For a bug fix, first write a test that reproduces the bug and fails, then fix the bug.
- Test one behaviour per test, use Arrange-Act-Assert, and make assertions specific (exact values, error types and messages). Don't use `toBeTruthy()` when the exact value is known, and don't rely on a giant snapshot as the only assertion.
- Mock only at boundaries (network, time, filesystem, IPC). Never mock the unit under test. Use fake timers instead of sleeps.
- Keep tests deterministic and isolated: no real network, no dependence on test order, no flaky timing.
- Reject tests that can't fail, that only check whether a mock was called, that copy the production logic into the test, or that duplicate another test.
- Sanity check: break the code briefly, confirm the new test fails, then restore the code.
- Use the repo's existing test framework, helpers, fixtures and file layout.

## Phase 6b: Test on the RDE with ATR, on video, and fix what it finds

1. Load /atr-localdev and /record-demo-on-dev-machine first and follow them.
2. Put the branch on the RDE and make it live. Frontend changes go into the served checkout, with a restore script that puts it back afterwards. Desktop (opal-desktop) changes run from a worktree with `electron-forge start`.
3. Drive every changed user flow, and the nearby flows the change could break: ATR for the web app, CDP and xdotool on the app's window for the desktop app. For a feature flag, test both states and the switch between them.
4. Record the run as MP4: `atr-localdev.sh up --bg --record` or `screen.sh rec` for the web app. For opal-desktop, run it on its own Xvfb display and record with `ffmpeg -f x11grab`. Burn in short captions naming each step.
5. Before sharing, check frames from the video: the feature is visible and readable, no credentials, emails or tokens are on screen, and no DevTools window or error overlay covers it.
6. **If the run shows a bug or a gap, fix it.** Fold the fix into the commit it belongs to, re-run the Phase 6 checks, then test and record again. Loop until the recorded run is clean. Only report a known failure when you can't fix it, and say so plainly.
7. Clean up the RDE: stop what you started and put any served checkout back as you found it.

## Phase 7: Report

Summarize:

- The chosen approach and why, and the alternatives you rejected and why
- The patterns and principles applied, and where
- Performance and memory considerations
- The commit list in order (type, scope and one-line summary each)
- Tests added or updated, and before/after results against the baseline
- **The test videos:** what ran on the RDE and what each video shows. Publish each MP4 as an artifact and link it. For a PR, also post them in a PR comment from Abu's Mac (`gh pr comment --attach`).
- Risks, assumptions and follow-ups
- **End with the full list of source links you consulted**, so the user can verify them.

## Anti-patterns to reject

God classes or functions, premature abstraction, patterns used for their own sake, deep inheritance, copy-paste duplication, hidden global state, unbounded caches or listeners, silent catch blocks, drive-by refactors outside the task's scope, mixed-type or "WIP" commits, commits that fix or refactor the branch's own earlier commits, noise comments, log spam or logs without context, tests that can't fail, and reporting a change as tested without an RDE run on video.

## Personal working rules (Abu)

- **opal-app location:** the code goes on the RDE or the local Mac (ask which, Phase 0). Testing always happens on an RDE with ATR and is recorded on video.
- **Own PR branches:** keep the branch and every commit pure. Fold later changes to this branch's own commits into those commits (fixup + autosquash + `--force-with-lease`). Only genuinely new feat, fix, refactor or perf work gets a new commit (see "Branch hygiene").
- Always end the response with the source links used.
