# TrustCode AI - Hallucination Detector

**Author:** AliHasan  
**Version:** 1.0.0  
**License:** MIT  
**Repository:** https://github.com/Alool266

---

## Overview

TrustCode AI is a professional-grade static analysis tool designed to detect potential AI-generated code hallucinations in Python projects. By leveraging structural metrics derived from Abstract Syntax Tree (AST) analysis, the tool identifies code patterns that commonly indicate AI hallucinations—such as excessive complexity, inadequate documentation, and unusual control flow.

### Key Capabilities

- Zero external dependencies (pure Python standard library)
- AST-based accurate code parsing
- Multi-metric scoring system
- Detailed risk assessment with actionable insights
- Self-contained and portable

---

## Architecture

```mermaid
flowchart TD
    A[Python Source Code] --> B[AST Parser]
    B --> C[Function Extractor]
    
    C --> D{For Each Function}
    
    D --> E[Calculate Cyclomatic Complexity]
    D --> F[Count Comments & Code Lines]
    D --> G[Analyze Nesting Depth]
    D --> H[Measure Function Length]
    D --> I[Track Early Returns]
    
    E --> J[Metrics Aggregation]
    F --> J
    G --> J
    H --> J
    I --> J
    
    J --> K[Weighted Scoring Algorithm]
    
    K --> L{Risk Classification}
    
    L -- Score > 60% --> M[🔴 HIGH RISK]
    L -- Score 30-60% --> N[🟡 MEDIUM RISK]
    L -- Score < 30% --> O[🟢 LOW RISK]
    
    M --> P[Generate Report]
    N --> P
    O --> P
    
    P --> Q[Console Output + File]
    
    style A fill:#e3f2fd
    style Q fill:#e8f5e9
    style M fill:#ffebee
    style N fill:#fff3e0
    style O fill:#e8f5e9
```

---

## Installation

### Prerequisites

- Python 3.8 or higher
- No additional packages required (uses only standard library)

### Setup

```bash
# Clone or download the repository
# Navigate to the project directory
cd TrustCode_Final_Test

# Verify Python installation
python --version  # Should output 3.8+
```

---

## Usage

### Command Line Interface

```bash
# Analyze a single Python file
python hallucination_detector.py <file_path>

# Example
python hallucination_detector.py my_script.py
```

### Sample Output

```
================================================================================
TrustCode AI Hallucination Detector - Analysis Report
================================================================================

File: hallucination_detector.py
Total Functions Analyzed: 23
Average Hallucination Probability: 11.7%

Detailed Analysis:
--------------------------------------------------------------------------------

Function: analyze_function (line 205)
  Risk Level: MEDIUM (37.2%)
  Cyclomatic Complexity: 15
  Comment Density: 0.20
  Nesting Depth: 3
  Function Length: 45 lines
  Flags: High complexity (15)

Function: count_code_lines (line 175)
  Risk Level: MEDIUM (40.5%)
  Cyclomatic Complexity: 10
  Comment Density: 0.05
  Nesting Depth: 4
  Function Length: 20 lines

...

Interpretation:
  LOW (<30%):   Likely human-written or well-structured AI code
  MEDIUM (30-60%): Some structural concerns, review recommended
  HIGH (>60%):  High probability of AI hallucination, requires review
================================================================================

Report saved to: test_log.txt
```

---

## How It Works

### Detection Pipeline

```mermaid
flowchart LR
    S[Source Code] --> P[Parse AST]
    P --> V[Visit Functions]
    V --> M[Collect Metrics]
    M --> C[Calculate Score]
    C --> R[Generate Report]
    
    style S fill:#e1f5fe
    style R fill:#c8e6c9
```

### Metrics Collected

| Metric | Description | Weight | Danger Threshold |
|--------|-------------|--------|------------------|
| **Cyclomatic Complexity** | Number of independent paths through code | 30% | >15 |
| **Comment Density** | Ratio of comment lines to code lines | 25% | <0.05 |
| **Nesting Depth** | Maximum indentation level | 20% | >6 |
| **Function Length** | Lines of code per function | 15% | >100 |
| **Early Returns** | Count of return/raise statements | 10% | >5 |

### Scoring Algorithm

```
Hallucination Probability = 
  (Complexity Penalty × 0.30) +
  (Comment Density Penalty × 0.25) +
  (Nesting Penalty × 0.20) +
  (Length Penalty × 0.15) +
  (Early Return Penalty × 0.10)
```

Each penalty is normalized to a 0-1 scale based on threshold violations.

---

## Project Structure

```
TrustCode_Final_Test/
├── hallucination_detector.py   # Main analysis engine
├── browse_research.py          # Research automation script
├── test_log.txt                # Sample output (self-test)
├── README.md                   # Documentation
└── .gitignore                  # Git ignore rules
```

---

## Testing

### Self-Test

The detector has been validated by analyzing its own source code:

```bash
python hallucination_detector.py hallucination_detector.py
```

**Results:** 23 functions analyzed with an average hallucination probability of 11.7% (LOW risk), demonstrating that well-structured code—even with moderate complexity—scores within acceptable bounds.

### Test Cases

- ✅ Simple utility functions (CC 1-3): LOW risk
- ✅ Moderate complexity functions (CC 5-10): LOW to MEDIUM risk
- ✅ Complex analysis functions (CC 15+): MEDIUM risk (expected)
- ✅ Long functions with good documentation: MEDIUM risk (complexity-driven)

---

## Technical Details

### AST Visitor Pattern

The tool implements a custom `AdvancedComplexityVisitor` that extends `ast.NodeVisitor`:

```python
class AdvancedComplexityVisitor(ast.NodeVisitor):
    def __init__(self):
        self.complexity = 1
        self.nesting_stack = []
        self.max_nesting = 0
        self.early_returns = 0
        # ...
```

### Supported Python Constructs

- Functions (sync and async)
- Control flow: `if`, `for`, `while`, `with`, `try/except`
- Boolean operations (`and`, `or`)
- Ternary expressions (`x if cond else y`)
- Comprehensions with conditions
- Early returns and raises

---

## Limitations

- **Static Analysis Only**: Cannot detect runtime or semantic errors
- **False Positives**: Complex but legitimate code may be flagged
- **No Cross-File Analysis**: Each file is analyzed independently
- **Python Only**: Currently supports only Python 3.8+

---

## Future Roadmap

- [ ] Multi-language support (JavaScript, Java, Go)
- [ ] Integration with CI/CD pipelines
- [ ] Configurable threshold profiles
- [ ] HTML/JSON report generation
- [ ] Machine learning model for adaptive scoring
- [ ] GitHub Action for automated PR checks

---

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a Pull Request

---

## Author

**AliHasan**  
GitHub: [@Alool266](https://github.com/Alool266)

---

## Acknowledgments

- Built with Python's `ast` module
- Inspired by research in AI code quality and hallucination detection
- Screenshot capabilities via Playwright

---

## License

MIT License - see LICENSE file for details.

---

**Note:** This tool is designed to assist developers in identifying potentially problematic AI-generated code. It should be used as part of a comprehensive code review process, not as a sole determinant of code quality.
