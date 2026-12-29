# Sai Lokesh Posa | SOC Investigation Portfolio

Cybersecurity engineer with experience in risk assessment, security validation and external SOC coordination. Microsoft SC-200 certified. This repository demonstrates independent practice with synthetic telemetry. It contains no employer or customer evidence.

| Project | Evidence | Skills demonstrated |
|---|---|---|
| [Identity alert triage](projects/01-identity.md) | Authentication events | Sentinel KQL, prioritization, escalation |
| [Endpoint alert investigation](projects/02-endpoint.md) | Endpoint events | Splunk SPL, process context, incident scoping |
| [SOC telemetry control validation](projects/03-telemetry.md) | Log source inventory and test events | Monitoring coverage, risk ownership, remediation validation |

Run the reproducible local checks with `python3 verify_cases.py` from the repository root. Python 3 standard library only. The included KQL and SPL are queries for manually importing the fixtures into a SIEM. The local verifier checks the evidence using Python; it does not execute the SIEM queries.
