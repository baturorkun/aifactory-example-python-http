# AI Factory Python HTTP Server Example

This repository is an example Python target project for [baturorkun/aifactory](https://github.com/baturorkun/aifactory).

It demonstrates how a separate Python project can be driven by AI Factory using requirement files, constraint files, handoff packages, local checks, and optional LLM API runs.

## What This Example Builds

This project implements a minimal Python HTTP server using the Python standard library.

Current behavior:

- starts an HTTP server on `localhost:8000`,
- handles `GET /`,
- returns HTTP `200`,
- responds with exactly `Hello World`,
- uses no Flask, FastAPI, Django, external HTTP framework, Node.js, or TypeScript.

## Required Sibling Repo

This project depends on the AI Factory core repo being available as a sibling directory:

```text
agentic/
  aifactory/        # https://github.com/baturorkun/aifactory
  myproject/        # this repo
```

The local scripts expect this path:

```text
../aifactory
```

If your folder structure is different, update these files:

```text
package.json
factory.config.json
```

## How This Project Was Created

This repository was originally created as an AI Factory target project using the Python template.

From the sibling `aifactory` repo:

```bash
cd agentic/aifactory
pnpm factory new myproject --template python
cd ../myproject
```

That command created the initial target-project structure:

```text
requirements/
constraints/
handoffs/
runs/
templates/
src/main.py
tests/test_main.py
factory.config.json
package.json
pyproject.toml
```

After that, the HTTP server feature was described with:

```text
requirements/RQ-0001-python-http-hello-world.md
constraints/RQ-0001-python-http-hello-world.json
```

## Setup

Clone both repositories into the same parent directory:

```bash
mkdir agentic
cd agentic

git clone https://github.com/baturorkun/aifactory.git
git clone <this-repo-url> myproject
```

Install AI Factory dependencies:

```bash
cd aifactory
pnpm install
pnpm -r run typecheck
```

Then move into this target project:

```bash
cd ../myproject
```

## Run The App

Start the server:

```bash
python3 src/main.py
```

Open:

```text
http://localhost:8000
```

Expected response:

```text
Hello World
```

Stop the server with `Ctrl+C`.

## Local Checks

Run Python compile check:

```bash
pnpm typecheck
```

Run tests:

```bash
pnpm test
```

The tests start the HTTP server on a temporary port and verify the `/` response without requiring a long-running manual server process.

## AI Factory Files

This repo contains AI Factory target-project files:

```text
requirements/
constraints/
handoffs/
runs/
factory.config.json
```

Requirement:

```text
requirements/RQ-0001-python-http-hello-world.md
```

Constraints:

```text
constraints/RQ-0001-python-http-hello-world.json
```

The requirement ID is:

```text
RQ-0001-python-http-hello-world
```

## Handoff Mode: No API Cost

Use handoff mode when you do not want to spend API calls.

```bash
pnpm factory handoff RQ-0001-python-http-hello-world
```

This creates:

```text
handoffs/RQ-0001-python-http-hello-world/handoff.md
```

Handoff mode does not call an LLM API and does not modify app code by itself. It only creates an implementation brief containing:

- requirement markdown,
- constraints JSON,
- target project root,
- allowed paths,
- configured local check commands,
- current file list.

You can then give that handoff file to a human or local assistant for implementation.

## Mock Pipeline Mode: No API Cost

If `.env` is not configured, `factory.config.json` falls back to the mock provider automatically.

```bash
pnpm factory run RQ-0001-python-http-hello-world
```

With no `.env`, this runs mock. Mock is useful for checking the pipeline and config, but it does not implement the real feature.

You can also force mock mode explicitly:

```bash
pnpm factory run RQ-0001-python-http-hello-world --dry-run
```

## API Pipeline Mode

To let AI Factory call a real model provider, create a local `.env` file.

Start from the example:

```bash
cp .env.example .env
```

Then edit `.env` and add your real key.

Gemini example:

```bash
AI_PROVIDER=gemini
AI_MODEL=gemini-2.5-flash
AI_REVIEWER_MODEL=gemini-2.5-flash
AI_BASE_URL=https://generativelanguage.googleapis.com/v1beta
AI_API_KEY=replace_me
```

Run full pipeline:

```bash
pnpm factory run RQ-0001-python-http-hello-world
```

Run lower-cost fast mode:

```bash
pnpm factory run RQ-0001-python-http-hello-world --fast
```

Fast mode skips some review agents and uses fewer LLM calls.

## Useful Factory Commands

List recent runs:

```bash
pnpm factory status
```

Show a specific run:

```bash
pnpm factory status <run-id>
```

Show logs:

```bash
pnpm factory logs <run-id>
```

List artifacts:

```bash
pnpm factory artifacts <run-id>
```

Create handoff:

```bash
pnpm factory handoff <requirement-id>
```

Run pipeline:

```bash
pnpm factory run <requirement-id>
```

## Project Structure

```text
src/
  main.py
  __init__.py
tests/
  test_main.py
requirements/
constraints/
handoffs/
runs/
factory.config.json
package.json
pyproject.toml
```

## Security Notes

Do not commit `.env`.

This repo ignores:

```text
.env
runs/
dist/
node_modules/
.DS_Store
```

Commit `.env.example` only.

## Dependency Note

This repo intentionally does not vendor AI Factory. It is a separate target project that points to the sibling core repo:

```text
../aifactory
```

Core project:

[baturorkun/aifactory](https://github.com/baturorkun/aifactory)
