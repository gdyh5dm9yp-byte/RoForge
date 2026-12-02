"""Small Rich interface shared by the menu and direct commands."""
import argparse
from pathlib import Path

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table
from rich.text import Text
from rich.tree import Tree

from . import __version__
from .analyzers import analyze_code, analyze_performance, dependencies

console = Console(highlight=False)


def banner() -> None:
    logo = Text("[R/F]  RoForge", style="bold cyan")
    logo.append(f"  {__version__}\n", style="dim")
    logo.append("Roblox Developer Toolkit  /  offline prototype", style="dim")
    console.print(Panel(logo, border_style="cyan", padding=(1, 2)))


def run(mode: str, path: str) -> int:
    target = Path(path).expanduser()
    try:
        if not target.exists():
            raise ValueError(f"Path does not exist: {target}")
        if target.is_dir():
            paths = sorted(p for p in target.rglob("*")
                           if p.is_file() and not p.is_symlink()
                           and p.suffix.lower() in {".lua", ".luau"})
        elif target.is_file() and target.suffix.lower() in {".lua", ".luau"}:
            paths = [target]
        else:
            raise ValueError("Choose a .lua / .luau file or a directory.")
        if not paths:
            raise ValueError("No .lua or .luau files found.")
    except (OSError, ValueError) as error:
        console.print(Text(str(error), style="red"))
        return 1

    tree = Tree(Text("Direct require() references", style="bold cyan"))
    errors = 0
    for file in paths:
        label = str(file.relative_to(target)) if target.is_dir() else file.name
        try:
            source = file.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as error:
            console.print(Text(f"{label}: {error}", style="red"))
            errors += 1
            continue
        if mode == "deps":
            branch = tree.add(Text(label, style="bold"))
            refs = dependencies(source)
            for ref in refs:
                branch.add(Text(f"L{ref.line} -> {ref.target}"))
            if not refs:
                branch.add(Text("No supported require() calls found.", style="dim"))
        else:
            scan = analyze_code if mode == "code" else analyze_performance
            findings = scan(source)
            console.print(Text(label, style="bold cyan"))
            if not findings:
                console.print("  No matching patterns found.", style="dim")
                continue
            table = Table(box=None, expand=True, padding=(0, 1))
            table.add_column("Line", style="yellow", no_wrap=True)
            table.add_column("Rule", style="yellow", no_wrap=True)
            table.add_column("Warning / suggestion")
            for finding in findings:
                table.add_row(str(finding.line), finding.code, Text(finding.message))
            console.print(table)
    if mode == "deps":
        console.print(tree)
    console.print("Heuristic results only; review in Roblox Studio.", style="dim")
    return 1 if errors else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="RoForge — small offline Luau checks")
    parser.add_argument("--version", action="version", version=__version__)
    parser.add_argument("command", nargs="?", choices=["code", "perf", "deps"])
    parser.add_argument("path", nargs="?", help="Luau/Lua file or directory")
    args = parser.parse_args()
    if args.command and not args.path:
        parser.error("a command requires a file or directory path")
    banner()
    try:
        if args.command:
            return run(args.command, args.path)
        while True:
            console.print(Panel(
                "[cyan]1[/cyan]  Luau Code Analyzer\n"
                "[cyan]2[/cyan]  Performance Analyzer\n"
                "[cyan]3[/cyan]  Dependency Visualizer\n"
                "[dim]q  Quit[/dim]", title="Choose a tool", border_style="bright_black"))
            choice = Prompt.ask("Tool", choices=["1", "2", "3", "q"], default="q")
            if choice == "q":
                return 0
            path = Prompt.ask("File or directory").strip().strip('"')
            if not path:
                console.print("Please enter a path.", style="yellow")
                continue
            run({"1": "code", "2": "perf", "3": "deps"}[choice], path)
            console.print()
    except (KeyboardInterrupt, EOFError):
        console.print("\nGoodbye.", style="dim")
        return 0
