# Agent Practice

A small command-line AI coding agent built with Python, the OpenAI-compatible
client, and OpenRouter. It can ask a language model to inspect and operate on a
sample calculator project using a limited set of tools. The repository also
contains the calculator application itself.

This is a learning project and a toy example of an agent loop, not a secure or
production-ready coding assistant.

## What’s in the repository

- `main.py` runs the agent. It sends the prompt and conversation history to
  OpenRouter, processes tool calls, returns tool results to the model, and stops
  after 20 model turns if no final response is produced.
- `call_function.py` maps model-requested tool names to their Python
  implementations and uses the `calculator/` folder as the tools' working
  directory.
- `calculator/functions/` contains the tools exposed to the model:
  - List files and directories.
  - Read a file (up to 10,000 characters).
  - Write or overwrite a file.
  - Run a Python file with optional arguments.
- `calculator/` is the example codebase the agent can work with. Its calculator
  evaluates basic infix expressions with `+`, `-`, `*`, and `/`, then prints a
  JSON object containing the expression and result.
- `test_*.py` and `calculator/tests.py` are small examples for checking the
  file tools and calculator behavior.

## Requirements

- Python 3.13 or newer.
- [`uv`](https://docs.astral.sh/uv/) for installing dependencies and running
  the project.
- An OpenRouter API key.

## Setup

Install the project dependencies:

```bash
uv sync
```

Provide your OpenRouter key as an environment variable:

```bash
export OPENROUTER_API_KEY="your-api-key"
```

Alternatively, put `OPENROUTER_API_KEY=your-api-key` in a local `.env` file in
the project root. `.env` is ignored by Git; do not commit API keys.

## Running the calculator

Run the sample calculator directly:

```bash
uv run --directory calculator main.py "3 * 4 + 5"
```

It prints formatted JSON, for example:

```json
{
  "expression": "3 * 4 + 5",
  "result": 17
}
```

## Running the agent

Pass a request as a command-line argument:

```bash
uv run main.py "How does the calculator render results to the console?"
```

Use `--verbose` to print tool calls, tool results, and token usage:

```bash
uv run main.py "Explain how the calculator works" --verbose
```

The agent currently uses OpenRouter's `openrouter/free` model route and makes
up to 20 model requests per prompt. Free model availability and rate limits
depend on the upstream providers.

## Extending the project

Ideas for future improvements and experiments:

- Build a TypeScript version of the AI agent.
- Try other LLM providers or pin a specific OpenRouter model instead of using
  the rotating `openrouter/free` route.
- Add more carefully scoped tools, such as searching files or running
  automated tests.
- Improve handling of provider errors, rate limits, and retries.
- Teach the agent to diagnose and fix more complex bugs or refactor code.
- Experiment with letting the agent work on other codebases, after reviewing
  the tool permissions and committing any important work first.

## Safety note

This agent is for learning and experimentation only. Its tools can write files
and execute Python code. The path checks are not a security sandbox, and code
the agent runs may have access to resources available to the current user.
Giving an LLM filesystem or interpreter access is risky: use disposable or
otherwise trusted code, review changes and tool calls, and do not use this
project as-is on sensitive files or systems.
