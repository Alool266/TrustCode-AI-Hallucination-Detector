"""
TrustCode Final Test - AI Hallucination Detector
=================================================

This script analyzes Python code for potential AI-generated hallucinations
using structural metrics derived from the AST.

Detection strategies:
1. Cyclomatic Complexity - measures decision point density
2. Comment-to-Code Ratio - documentation adequacy
3. Nesting Depth - structural complexity
4. Function Length - maintainability indicator
5. Early Return Patterns - control flow analysis
"""

import ast
import sys
from typing import List, Dict, Tuple
from dataclasses import dataclass
from pathlib import Path


@dataclass
class HallucinationMetrics:
    """Metrics for detecting potential AI hallucinations."""
    filename: str
    function_name: str
    line: int
    cyclomatic_complexity: int
    comment_density: float
    nesting_depth: int
    function_length: int
    hallucination_probability: float
    flags: List[str]


class AdvancedComplexityVisitor(ast.NodeVisitor):
    """Advanced AST visitor with hallucination detection heuristics."""

    def __init__(self):
        self.complexity = 1
        self.nesting_stack = []
        self.max_nesting = 0
        self.early_returns = 0
        self.raises = 0
        self.assertions = 0

    def visit_FunctionDef(self, node):
        """Track function boundaries."""
        self._push_nesting()
        self.generic_visit(node)
        self._pop_nesting()

    def visit_AsyncFunctionDef(self, node):
        """Track async function boundaries."""
        self.visit_FunctionDef(node)

    def visit_If(self, node):
        """If statements increase complexity."""
        self.complexity += 1
        self._push_nesting()
        self.generic_visit(node)
        self._pop_nesting()

    def visit_For(self, node):
        """For loops increase complexity."""
        self.complexity += 1
        self._push_nesting()
        self.generic_visit(node)
        self._pop_nesting()

    def visit_While(self, node):
        """While loops increase complexity."""
        self.complexity += 1
        self._push_nesting()
        self.generic_visit(node)
        self._pop_nesting()

    def visit_With(self, node):
        """With statements increase complexity."""
        self.complexity += 1
        self._push_nesting()
        self.generic_visit(node)
        self._pop_nesting()

    def visit_Try(self, node):
        """Try blocks increase complexity."""
        self.complexity += 1
        self._push_nesting()
        self.generic_visit(node)
        self._pop_nesting()

    def visit_ExceptHandler(self, node):
        """Except handlers add complexity."""
        self.complexity += 1
        self._push_nesting()
        self.generic_visit(node)
        self._pop_nesting()

    def visit_Return(self, node):
        """Track early returns."""
        self.early_returns += 1
        self.generic_visit(node)

    def visit_Raise(self, node):
        """Track exception raises."""
        self.raises += 1
        self.generic_visit(node)

    def visit_Assert(self, node):
        """Track assertions."""
        self.assertions += 1
        self.generic_visit(node)

    def visit_BoolOp(self, node):
        """Boolean operations with multiple conditions increase complexity."""
        self.complexity += len(node.values) - 1
        self.generic_visit(node)

    def visit_IfExp(self, node):
        """Ternary operators increase complexity."""
        self.complexity += 1
        self.generic_visit(node)

    def visit_comprehension(self, node):
        """Comprehensions with conditions increase complexity."""
        if node.ifs:
            self.complexity += len(node.ifs)
        self.generic_visit(node)

    def _push_nesting(self):
        """Track nesting depth."""
        self.nesting_stack.append(True)
        self.max_nesting = max(self.max_nesting, len(self.nesting_stack))

    def _pop_nesting(self):
        """Decrease nesting depth."""
        if self.nesting_stack:
            self.nesting_stack.pop()


def count_comments(source_lines: List[str]) -> int:
    """Count comment lines and docstrings."""
    comment_count = 0
    in_multiline = False
    multiline_char = None

    for line in source_lines:
        stripped = line.strip()

        if not stripped:
            continue

        # Handle multiline strings (docstrings)
        if in_multiline:
            if multiline_char in stripped:
                in_multiline = False
            continue

        # Check for multiline string start
        if stripped.startswith('"""') or stripped.startswith("'''"):
            multiline_char = stripped[:3]
            comment_count += 1
            if stripped.count(multiline_char) == 1:
                in_multiline = True
            continue

        # Single line comments
        if stripped.startswith('#'):
            comment_count += 1

    return comment_count


def count_code_lines(source_lines: List[str]) -> int:
    """Count non-empty, non-comment lines."""
    code_count = 0
    in_multiline = False

    for line in source_lines:
        stripped = line.strip()

        if not stripped:
            continue

        if in_multiline:
            if '"""' in stripped or "'''" in stripped:
                in_multiline = False
            continue

        if stripped.startswith('#'):
            continue

        if stripped.startswith('"""') or stripped.startswith("'''"):
            char = stripped[:3]
            if stripped.count(char) == 1:
                in_multiline = True
            continue

        code_count += 1

    return code_count


def analyze_function(node: ast.FunctionDef, source_lines: List[str]) -> HallucinationMetrics:
    """
    Analyze a single function for hallucination indicators.

    Returns:
        HallucinationMetrics with calculated scores
    """
    visitor = AdvancedComplexityVisitor()
    visitor.visit(node)

    # Extract function source
    line_start = node.lineno
    line_end = node.end_lineno if hasattr(node, 'end_lineno') and node.end_lineno else line_start
    func_lines = source_lines[line_start - 1:line_end]

    comment_count = count_comments(func_lines)
    code_line_count = count_code_lines(func_lines)
    comment_density = comment_count / code_line_count if code_line_count > 0 else 0

    # Calculate hallucination probability
    flags = []

    # Complexity warning
    if visitor.complexity > 15:
        flags.append(f"Very high complexity ({visitor.complexity})")
    elif visitor.complexity > 10:
        flags.append(f"High complexity ({visitor.complexity})")

    # Comment density warning
    if comment_density < 0.05 and code_line_count > 20:
        flags.append(f"Very low comment density ({comment_density:.2f})")
    elif comment_density < 0.1 and code_line_count > 20:
        flags.append(f"Low comment density ({comment_density:.2f})")

    # Nesting depth warning
    if visitor.max_nesting > 6:
        flags.append(f"Deep nesting (depth {visitor.max_nesting})")
    elif visitor.max_nesting > 4:
        flags.append(f"Moderate nesting (depth {visitor.max_nesting})")

    # Function length warning
    if code_line_count > 100:
        flags.append(f"Very long function ({code_line_count} lines)")
    elif code_line_count > 50:
        flags.append(f"Long function ({code_line_count} lines)")

    # Early return/raise patterns
    if visitor.early_returns > 3:
        flags.append(f"Many early returns ({visitor.early_returns})")

    # Calculate probability score (0-100)
    score = 0
    score += min(visitor.complexity / 20 * 30, 30)  # Complexity: up to 30 points
    score += (1 - min(comment_density * 10, 1)) * 25  # Comment density: up to 25 points
    score += min(visitor.max_nesting / 10 * 20, 20)  # Nesting: up to 20 points
    score += min(code_line_count / 100 * 15, 15)  # Length: up to 15 points
    score += min(visitor.early_returns / 5 * 10, 10)  # Early returns: up to 10 points

    return HallucinationMetrics(
        filename="",
        function_name=node.name,
        line=node.lineno,
        cyclomatic_complexity=visitor.complexity,
        comment_density=comment_density,
        nesting_depth=visitor.max_nesting,
        function_length=code_line_count,
        hallucination_probability=score,
        flags=flags
    )


def analyze_file(filepath: str) -> List[HallucinationMetrics]:
    """
    Analyze a Python file for AI hallucination indicators.

    Args:
        filepath: Path to Python file

    Returns:
        List of HallucinationMetrics for each function
    """
    with open(filepath, 'r', encoding='utf-8') as f:
        source = f.read()

    source_lines = source.splitlines()
    tree = ast.parse(source)

    metrics_list = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            metrics = analyze_function(node, source_lines)
            metrics.filename = filepath
            metrics_list.append(metrics)

    return metrics_list


def generate_summary(metrics_list: List[HallucinationMetrics]) -> str:
    """Generate a summary report."""
    if not metrics_list:
        return "No functions found for analysis."

    lines = [
        "=" * 80,
        "TrustCode AI Hallucination Detector - Analysis Report",
        "=" * 80,
        "",
        f"File: {metrics_list[0].filename}",
        f"Total Functions Analyzed: {len(metrics_list)}",
        f"Average Hallucination Probability: {sum(m.hallucination_probability for m in metrics_list) / len(metrics_list):.1f}%",
        "",
        "Detailed Analysis:",
        "-" * 80
    ]

    # Sort by probability (highest first)
    sorted_metrics = sorted(metrics_list, key=lambda x: x.hallucination_probability, reverse=True)

    for m in sorted_metrics:
        risk_level = "HIGH" if m.hallucination_probability > 60 else "MEDIUM" if m.hallucination_probability > 30 else "LOW"
        lines.extend([
            f"\nFunction: {m.function_name} (line {m.line})",
            f"  Risk Level: {risk_level} ({m.hallucination_probability:.1f}%)",
            f"  Cyclomatic Complexity: {m.cyclomatic_complexity}",
            f"  Comment Density: {m.comment_density:.2f}",
            f"  Nesting Depth: {m.nesting_depth}",
            f"  Function Length: {m.function_length} lines",
            f"  Flags: {'; '.join(m.flags) if m.flags else 'None'}"
        ])

    lines.extend([
        "",
        "=" * 80,
        "Interpretation:",
        "  LOW (<30%):   Likely human-written or well-structured AI code",
        "  MEDIUM (30-60%): Some structural concerns, review recommended",
        "  HIGH (>60%):  High probability of AI hallucination, requires review",
        "=" * 80
    ])

    return "\n".join(lines)


def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        print("Usage: python hallucination_detector.py <python_file>")
        sys.exit(1)

    filepath = sys.argv[1]
    metrics_list = analyze_file(filepath)

    report = generate_summary(metrics_list)
    print(report)

    # Save to test_log.txt
    output_path = Path("test_log.txt")
    output_path.write_text(report, encoding='utf-8')
    print(f"\nReport saved to: {output_path}")


if __name__ == "__main__":
    main()
