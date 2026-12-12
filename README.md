# InfraMind AI

### A Lightweight Agent Skill for Infrastructure Data Intelligence

InfraMind AI is a lightweight, Python-based infrastructure
data analysis tool designed to help IT teams understand
server resource utilization and identify potential issues.

Built as an extension inspired by Google Code Vipassana
Season 17: Agent-Ready Data Prep.

## Features

- Read infrastructure metrics from CSV datasets.
- Analyze CPU, RAM, and storage utilization.
- Detect threshold-based anomalies.
- Classify findings as WARNING or CRITICAL.
- Generate operational recommendations.
- Produce automated Markdown health reports.
- Run locally without paid APIs or cloud deployment.

## Architecture

```text
Infrastructure CSV
       |
       v
   CSV Loader
       |
       v
  Data Analyzer
       |
       +---- CPU Analysis
       |
       +---- RAM Analysis
       |
       +---- Storage Analysis
       |
       v
 Anomaly Detection
       |
       v
 Recommendation Engine
       |
       v
 Markdown Health Report
```

## Requirements

- Python 3.10 or newer
- Git (optional)

No third-party Python packages are required.

## Project Structure

```text
infra-mind-ai/
├── data/
│   └── infrastructure.csv
├── src/
│   └── analyzer.py
├── skills/
│   └── infra-mind-agent/
│       └── SKILL.md
├── tests/
│   └── test_analyzer.py
├── reports/
├── docs/
│   └── BLOG_POST.md
└── README.md
```

## Quick Start

Clone the repository:

```bash
git clone https://github.com/vincentiusindrayanto/infra-mind-ai.git
cd infra-mind-ai
```

Run the analyzer:

```bash
python3 src/analyzer.py data/infrastructure.csv
```

Run automated tests:

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

## Default Thresholds

| Metric | Warning Threshold |
|---|---:|
| CPU | 80% |
| RAM | 85% |
| Storage | 90% |

Severity:
- WARNING: Threshold reached.
- CRITICAL: Utilization reaches 95% or higher.

## Sample Results

The sample dataset contains:
- 12 infrastructure records
- 4 monitored servers
- 7 detected findings
- Automated recommendations

Generated report:

`reports/latest-report.md`

## Agent Skill

See:

`skills/infra-mind-agent/SKILL.md`

The skill describes the workflow, supported inputs,
analysis rules, safety considerations, and expected outputs.

## Testing

Five automated tests cover:
- Normal data analysis
- Anomaly detection
- Invalid metric validation
- Empty dataset handling
- Markdown report generation

## Technology

- Python
- CSV
- Markdown
- Git

## Cost and Privacy

Designed for local execution without paid APIs,
external databases, or cloud deployment.

Infrastructure datasets should be sanitized before sharing.

## Limitations

This version uses static thresholds and rule-based
recommendations. It does not perform predictive analytics
or automatically change infrastructure configurations.

## Google Code Vipassana Season 17

Theme: Agentic Data Science on Google Cloud

Reference project:
https://github.com/AbiramiSukumaran/project-02-knowledge-catalog-semantics

InfraMind AI is an independent extension project
inspired by the Agent-Ready Data Prep learning track.

## License

Apache License 2.0
