# Building InfraMind AI: A Lightweight Agent Skill for Infrastructure Data Intelligence

## Introduction

Infrastructure teams regularly monitor CPU, memory, and
storage utilization across their server environments.

However, raw monitoring data does not always provide
a clear operational summary.

InfraMind AI was created as a lightweight approach to
transform infrastructure CSV data into actionable
health reports.

This project was developed as an independent extension
inspired by Google Code Vipassana Season 17, particularly
the Agent-Ready Data Prep learning track.

## The Problem

Infrastructure metrics are often stored as time-series
records or exported CSV files.

Manually reviewing these records can make it difficult
to identify resource pressure and prioritize investigation.

InfraMind AI addresses this problem with a simple,
local analysis workflow.

## The Solution

InfraMind AI reads infrastructure CSV datasets and
analyzes three resource metrics:

- CPU utilization
- RAM utilization
- Storage utilization

It identifies threshold violations, classifies findings,
and generates operational recommendations.

## Architecture

The application follows a simple processing pipeline:

1. CSV Loader validates and reads input records.
2. Data Analyzer groups records by hostname.
3. Threshold Engine identifies resource violations.
4. Recommendation Engine provides operational guidance.
5. Report Generator creates a Markdown health report.

## Implementation

The project uses Python and its standard library.

No paid AI API, external database, or cloud deployment
is required for the current version.

Default warning thresholds:

| Metric | Threshold |
|---|---:|
| CPU | 80% |
| RAM | 85% |
| Storage | 90% |

Findings at 95% utilization or higher are classified
as CRITICAL.

## Demonstration Results

The sample dataset contains 12 records across four servers.

The analyzer identified seven findings:

- Three WARNING findings.
- Four CRITICAL findings.

The most significant finding was storage utilization
reaching 99% on SRV-FILE-01.

The application generated a Markdown report containing
resource averages, findings, and recommendations.

## Testing

Five automated tests were implemented:

1. Normal infrastructure data.
2. Anomaly detection.
3. Invalid percentage validation.
4. Empty dataset validation.
5. Markdown report generation.

All five tests passed during local execution.

## Agent Skill

InfraMind AI includes a standalone skill definition
in `skills/infra-mind-agent/SKILL.md`.

It documents the agent's purpose, capabilities,
input requirements, analysis workflow, and safety rules.

The current implementation uses deterministic,
rule-based Python processing rather than a paid
external language model API.

## Limitations and Future Improvements

The current implementation uses static thresholds.
It does not perform predictive analysis or automatically
modify infrastructure resources.

Potential future improvements include:

- Configurable thresholds.
- Historical trend comparison.
- Additional infrastructure metrics.
- Interactive dashboards.
- Integration with existing monitoring platforms.

## Conclusion

InfraMind AI demonstrates how infrastructure data can
be transformed into a simple and actionable report
using lightweight Python processing.

The project prioritizes simplicity, reproducibility,
local execution, and zero dependency on paid AI APIs.

## Project Reference

Google Code Vipassana Season 17:
https://codevipassana.dev

Reference repository:
https://github.com/AbiramiSukumaran/project-02-knowledge-catalog-semantics
