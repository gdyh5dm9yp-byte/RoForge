"""Pattern-based hints; never parse, execute, or modify Luau."""
from dataclasses import dataclass
import re


@dataclass(frozen=True)
class Warning:
    line: int
    code: str
    message: str


@dataclass(frozen=True)
class Dependency:
    line: int
    target: str


# Mask common comments and strings while preserving offsets and line numbers.
# This is a lightweight lexical filter, not a Luau parser.
_TOKENS = re.compile(
    r"--\[(?P<comment_eq>=*)\[.*?\](?P=comment_eq)\]"
    r"|--[^\n]*"
    r"|\[(?P<string_eq>=*)\[.*?\](?P=string_eq)\]"
    r"|'(?:\\.|[^'\\])*'|\"(?:\\.|[^\"\\])*\"|`(?:\\.|[^`\\])*`",
    re.DOTALL,
)


def mask(source: str) -> str:
    return _TOKENS.sub(
        lambda m: "".join("\n" if c == "\n" else " " for c in m[0]), source
    )


_CODE_RULES = (
    ("C001", r"!=", "Luau uses ~= instead of !=."),
    ("C002", r"&&|\|\|", "Luau uses 'and' / 'or' instead of && / ||."),
    ("C003", r"\bgame\s*\.\s*GetService\s*\(",
     "Use game:GetService(...) for the normal method call."),
)
_PERFORMANCE_RULES = (
    ("P001", r"\bwhile\s+true\s+do\b",
     "Review this endless loop: ensure it yields (for example task.wait())."),
    ("P002", r"(?<![\w.:])(?:wait|spawn|delay)\s*\(",
     "Legacy scheduler call: consider task.wait / task.spawn / task.delay."),
    ("P003", r":\s*GetDescendants\s*\(",
     "This allocates a descendant list. Cache or narrow repeated scans when safe."),
)


def _scan(source: str, rules: tuple) -> list[Warning]:
    clean = mask(source)
    results = [
        Warning(clean.count("\n", 0, m.start()) + 1, code, message)
        for code, pattern, message in rules
        for m in re.finditer(pattern, clean)
    ]
    return sorted(results, key=lambda item: (item.line, item.code))


def analyze_code(source: str) -> list[Warning]:
    return _scan(source, _CODE_RULES)


def analyze_performance(source: str) -> list[Warning]:
    return _scan(source, _PERFORMANCE_RULES)


def dependencies(source: str) -> list[Dependency]:
    """Return direct, single-line require arguments without nested parentheses."""
    clean = mask(source)
    results = []
    for match in re.finditer(r"(?<![\w.:])require\s*\(", clean):
        start = match.end()
        end = clean.find(")", start)
        if end == -1 or "\n" in clean[start:end] or "(" in clean[start:end]:
            continue
        target = source[start:end].strip()
        if target:
            results.append(Dependency(clean.count("\n", 0, match.start()) + 1, target))
    return results
