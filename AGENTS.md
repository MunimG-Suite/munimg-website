# Project Agent Rules

## D: Drive Execution And Storage (Mandatory)

- To keep C: free, run all tests, builds, and staging from an isolated per-task directory under `D:\CodexWork\MunimG-Suite\munimg-website\<task-id>\`. Keep disposable worktrees/copies, generated outputs, logs/reports, and task-local temporary/cache directories there.
- Before running tools, verify D: is available with enough free space. Redirect output, temporary, and cache paths for the current process only (including `TEMP`/`TMP` and applicable tool caches). Use a disposable D: source copy/worktree when tools write beside source.
- If D: is unavailable, space is insufficient, or any tool cannot be redirected, stop and report the blocker; never silently fall back to C:.
- Keep original source repositories in place. Do not change machine-wide environment or security settings. This rule takes precedence over older local commands or paths that would write these artifacts to C:.

## Bug Rating And Fix Threshold

- Rate each bug from 1 to 10 for frequency (how often it would happen) and
  severity (how bad its effect would be). Use 1 for the lowest rating and
  10 for the highest.
- Record both scores and their product: frequency x severity.
- If the product is below 5, file the bug as an issue and leave the code
  unchanged.

## App UI design and review

- Automatically use $app-ui-ux whenever designing, building, modifying, debugging or reviewing app UI. Read ~/.codex/skills/app-ui-ux/SKILL.md directly if the skill is missing from the catalog. Apply the relevant platform and workflow guidance, preserve the app design system and review changed screens for accessibility, responsive layout and interaction states.
