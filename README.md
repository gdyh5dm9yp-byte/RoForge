<p align="center"><img src="assets/logo.svg" alt="RoForge — Roblox Developer Toolkit" width="800"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE) [![GitHub stars](https://img.shields.io/github/stars/gdyh5dm9yp-byte/RoForge.svg?style=flat&cacheSeconds=300)](https://github.com/gdyh5dm9yp-byte/RoForge/stargazers) ![Version: 0.1.0-alpha](https://img.shields.io/badge/version-0.1.0--alpha-orange.svg) ![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)

[GitHub stars](https://github.com/gdyh5dm9yp-byte/RoForge/stargazers) · [MIT License](LICENSE) · v0.1.0-alpha · Python 3.10+

A lightweight, open-source terminal toolkit for reviewing Roblox Lua/Luau scripts. Built with Python and Rich. All analysis runs locally.

> [!WARNING]
> **Early alpha — v0.1.0-alpha.** RoForge is an experimental prototype. Features may behave unexpectedly, miss errors, or produce incorrect warnings. Bugs and breaking changes are possible. Always verify results in Roblox Studio.

## Disclaimer

RoForge is an independent open-source project and is not affiliated with or endorsed by Roblox Corporation or Anthropic. It does not execute or modify analyzed scripts, use AI, or send scripts to external services. The software is provided as-is under the MIT License.

## Features and roadmap

| Feature | Status | Notes |
| --- | --- | --- |
| Luau Code Analyzer | ✅ | Basic pattern-based warnings with line numbers |
| Performance Analyzer | ✅ | Three simple performance review hints |
| Dependency Visualizer | ✅ | Direct require() references in a terminal tree |
| Interactive terminal menu | ✅ | Rich panels and colored output |
| Recursive folder scanning | ✅ | Local Lua and Luau files |
| Offline analysis | ✅ | After installing dependencies |
| Additional code checks | 🚧 | Proposed future improvement |
| More performance patterns | 🚧 | Proposed future improvement |
| Local dependency resolution | 🚧 | Proposed future improvement |
| Improved error handling and tests | 🚧 | Proposed future improvement |

✅ — Implemented in the alpha; not necessarily bug-free.

🚧 — Proposed roadmap item; not implemented or guaranteed.

## Requirements and installation

Python **3.10 or later**, pip, and a terminal on Windows, macOS, or Linux.
From the extracted repository folder:

```sh
pip install .
roforge
```

A virtual environment is recommended:

```sh
python -m venv .venv
```

Activate it with `.venv\Scripts\Activate.ps1` in Windows PowerShell, or
`source .venv/bin/activate` on macOS/Linux. Then run `pip install .`.
On systems that use `python3`, substitute it for `python`.

Installation normally downloads Rich and build dependencies. **After installation,
all application features work offline.** An offline installation requires those
packages to be available locally already. If `roforge` is not found, activate the
same environment used for installation, or run `python -m roforge`.

## Usage

Run `roforge`, choose **1**, **2**, or **3**, then enter a `.lua` / `.luau` file
or directory path. Choose **q** to quit. Ctrl+C and end-of-input also exit.
Directories are scanned recursively; file symlinks are skipped during directory
scans. Use a focused scripts directory to avoid unrelated files.

The same three tools are available directly:

```sh
roforge code examples/Main.luau
roforge perf examples/Main.luau
roforge deps examples
roforge code "path with spaces/MyScript.luau"
roforge --version
roforge --help
```

Warnings show 1-based line numbers. No findings means no matching patterns, not
that the script is valid. Direct commands return `0` on completed analysis,
including warnings, `1` for file/path errors, and `2` for invalid CLI arguments.
The interactive menu stays open after input or file errors.

## The three features

### 1. Luau Code Analyzer

| Rule | Pattern | Suggestion |
| --- | --- | --- |
| C001 | `!=` | Use `~=`. |
| C002 | `&&` or `||` | Use `and` or `or`. |
| C003 | `game.GetService(` | Review the call; normally use `game:GetService(...)`. |

### 2. Performance Analyzer

| Rule | Pattern | Suggestion |
| --- | --- | --- |
| P001 | `while true do` | Check that the loop yields. |
| P002 | Bare `wait()`, `spawn()`, or `delay()` calls | Consider the corresponding `task` API. |
| P003 | `:GetDescendants()` | Consider caching or narrowing repeated scans. |

These are review hints, not measurements. P001 also flags loops that already
yield. P003 flags single calls too; it does not prove a call occurs in a loop.
Caching requires care when the hierarchy changes. No timings or performance
improvements are claimed.

### 3. Dependency Visualizer

Renders a Rich tree with each source file as a branch and each direct `require()`
argument as a leaf, including its line number. For example, `Main.luau` includes
`script.Parent.Config` at line 2 and `"Shared/Other"` at line 3.

Supports simple single-line arguments such as `require(script.Parent.Config)`,
`require("Shared/Other")`, and `require(12345)`. Displays the original argument;
it does not resolve it to a file, fetch assets, traverse transitive dependencies,
or detect cycles. Nested calls and multiline arguments are omitted. A string
reference in an example illustrates detection, not a guarantee of Roblox support.

## Deliberate limitations

- Pattern matching only: no Luau parser, type checker, syntax validation, scope
  analysis, profiler, autofix, or Roblox Studio integration.
- Common line/block comments and quoted/long-bracket strings are masked before
  checking. Backtick strings are masked in full, including interpolated code.
  Malformed strings/comments and unusual syntax may confuse the filter.
- Custom globals or shadowed names can cause false positives. Some valid calls
  are flagged, and many real errors are not detected.
- Only UTF-8 (optionally BOM) `.lua` and `.luau` files are read. Unreadable files
  are reported; other files in a directory can still be analyzed.
- Files are read into memory. This prototype is intended for small projects.
- Terminal colors depend on terminal support; Rich handles terminal rendering.

Always validate findings in Roblox Studio. `examples/Main.luau` deliberately
contains invalid operators and is an analysis fixture, not a runnable game script.
`examples/Clean.luau` and `examples/Config.luau` show clean inputs.

## Troubleshooting

**The `roforge` command is not found:** Activate the environment where you installed the package, or try `python -m roforge`.

**No files found:** Select a directory containing .lua or .luau files, or provide a direct file path.

**Unexpected warnings:** The analyzer uses heuristics, not a full parser. Verify the result in Roblox Studio and report reproducible issues on GitHub.

## Development and tests

```sh
python -m pip install -e .
python -m unittest discover -s tests -v
```

Three automated tests cover the code analyzer, performance analyzer, and direct
dependency extraction, including line numbers and ignored comments/strings.
The GitHub Actions workflow installs the package, runs these tests, and checks
the entry point on Windows, macOS, and Linux. A workflow configuration is not a
claim that remote CI has already passed.

Source is in `src/roforge/`, tests in `tests/`, and sample scripts in `examples/`.
See [CONTRIBUTING.md](CONTRIBUTING.md), [CHANGELOG.md](CHANGELOG.md), and
[SECURITY.md](SECURITY.md). Licensed under the [MIT License](LICENSE).

