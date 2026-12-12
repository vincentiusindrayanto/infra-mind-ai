---
name: infra-mind-agent
description: Analyze infrastructure CSV datasets, identify CPU, RAM, and storage threshold violations, and generate health reports with actionable recommendations.
---

# InfraMind AI – Infrastructure Data Intelligence Agent

## Purpose

Analyze infrastructure performance data using a lightweight,
local Python-based workflow.

The skill supports infrastructure monitoring and operational
decision-making without requiring external APIs or paid services.

## Capabilities

- Read infrastructure metrics from CSV files.
- Analyze CPU utilization.
- Analyze RAM utilization.
- Analyze storage utilization.
- Detect threshold-based anomalies.
- Classify findings by severity.
- Generate infrastructure health reports.
- Provide operational recommendations.

## Input Requirements

The CSV dataset must contain:

- timestamp
- hostname
- cpu_percent
- ram_percent
- storage_percent

Metric values must be between 0 and 100.

## Default Thresholds

| Metric | Warning Threshold |
|---|---:|
| CPU | 80% |
| RAM | 85% |
| Storage | 90% |

Severity classification:

- WARNING: Metric reaches its configured threshold.
- CRITICAL: Metric reaches or exceeds 95%.

## Workflow

1. Validate the input CSV.
2. Read infrastructure records.
3. Group records by hostname.
4. Calculate average CPU, RAM, and storage.
5. Identify threshold violations.
6. Generate recommendations.
7. Produce a Markdown health report.

## Execution

Run from the project root:

    python3 src/analyzer.py data/infrastructure.csv

Custom output:

    python3 src/analyzer.py data/infrastructure.csv \
      --output reports/infrastructure-report.md

## Recommendations

- CPU: Review intensive processes and workload distribution.
- RAM: Review memory consumption and application usage.
- Storage: Review disk usage, archive old data, and evaluate capacity.

Recommendations must be based on actual findings.

## Safety and Limitations

- Use local CSV files only.
- Do not upload infrastructure data to external services.
- Do not execute infrastructure changes automatically.
- Do not expose passwords, tokens, or sensitive information.
- Findings are threshold-based, not predictive diagnoses.
- Missing or invalid data must be reported, not fabricated.
- Never claim that a server is healthy based on incomplete data.

## Expected Output

A Markdown report containing:

1. Executive Summary
2. Resource Overview
3. Anomaly Findings
4. Severity Classification
5. Operational Recommendations

## Cost Policy

The skill must work without paid APIs, cloud deployment,
external databases, or additional cloud infrastructure.
