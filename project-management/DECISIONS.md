# InfraMind AI - Project Decisions

## Locked Decisions

1. Project name: InfraMind AI.
2. Purpose: Infrastructure Data Intelligence Agent.
3. Reference: Google Code Vipassana Season 17,
   Project 02 - Agent-Ready Data Prep.
4. Input: CSV infrastructure metrics.
5. Metrics: CPU, RAM, storage.
6. Detection: Rule-based thresholds.
7. Output: Markdown health report.
8. Runtime: Local Python.
9. Cost target: IDR 0.
10. No paid AI API or cloud deployment for v1.0.

## Default Thresholds

CPU: 80%
RAM: 85%
Storage: 90%

CRITICAL: 95% or above.
WARNING: Threshold reached but below 95%.

## Scope Protection

Do not add dashboards, databases, predictive AI,
multi-agent architecture, or cloud deployment
before v1.0 is published.

Any scope change requires explicit approval.
