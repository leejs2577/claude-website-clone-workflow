---
name: website-clone-workflow
description: Clone public websites into local runnable projects with site inspection, route mapping, asset capture, validation, and packaging. Use when asked to copy, clone, mirror, recreate, or reimplement a website.
argument-hint: [url] [mode]
---

# Website Clone Workflow

Inspect a live website, map its structure and behavior, choose the right clone mode, rebuild it as a runnable local project, validate it, and package the result.

If you were invoked directly and a URL was provided, treat `$0` as the target website.
If a second argument is provided, treat `$1` as a preferred mode such as `snapshot`, `service`, or `independent`.

## Additional resources

- For clone mode selection, read [references/clone-modes.md](references/clone-modes.md).
- For repeatable site inspection, run `${CLAUDE_SKILL_DIR}/scripts/inspect_site.py`.

## Workflow

### 1. Confirm the target and scope

Identify:
- target URL
- main page only or subpages too
- visual clone only or interactive clone too
- public behavior only or private/auth behavior too
- proxy wrapper or fully independent rebuild

If the request is ambiguous, infer the smallest working scope first and state the boundary clearly.

### 2. Inspect the live site

Inspect the target before coding.

Gather:
- page title
- linked CSS and JS
- image and asset paths
- route hints
- framework/library hints
- fetch or AJAX endpoint hints
- desktop/mobile behavior
- popups, drawers, filters, tabs, tables, and tooltips

Use the inspection script first, then supplement with direct visual inspection.

### 3. Choose the clone mode

Pick one mode:

1. **Static snapshot**
   - For simple public pages with low interactivity.

2. **Service clone**
   - For public dashboards or tool-like products.
   - Prefer modern app stacks such as Next.js when the user wants a maintainable wrapper or migration target.

3. **Independent reimplementation**
   - For cases where the user wants the service to work without the original backend.
   - Replace inaccessible backend behavior with official public APIs, local storage, or a new backend.

### 4. Rebuild in a stable order

Recreate:
1. layout shell
2. typography and color system
3. navigation and routes
4. major content sections
5. interactive states
6. data hooks or API routes

Prioritize exact structure, spacing, and hierarchy before visual polish.

### 5. Handle backend-dependent features explicitly

If the original site depends on login, quotas, or proprietary metrics:
- separate visual fidelity from backend fidelity
- say which parts are proxied, stubbed, replaced, or redesigned
- use official APIs when the user wants an independent rebuild

Do not silently invent private backend behavior.

### 6. Validate locally

Check:
- install
- build
- dev or preview server
- `/`
- key subroutes
- representative interaction paths
- asset loading
- API route error handling when relevant

### 7. Package and report

When complete:
- exclude heavy caches such as `node_modules`, build output, and `.git`
- create a clean archive
- provide exact local run commands
- report what is faithfully cloned and what was intentionally replaced

## Direct invocation examples

- `/website-clone-workflow https://example.com`
- `/website-clone-workflow https://example.com service`

## Typical natural-language triggers

- “이 웹사이트를 로컬에서 돌아가게 똑같이 클론해줘”
- “서비스형 클론 프로젝트로 옮겨줘”
- “이 사이트 구조를 분석해서 그대로 복제해줘”
- “웹사이트 크론해줘”
