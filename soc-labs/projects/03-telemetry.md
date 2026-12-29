# SOC telemetry control validation | GRC and detection coverage

**Control objective.** Each required log source must emit a searchable test event in the previous 15 minutes. The test clock is 12:10 UTC on 5 January 2026.

**Evidence.** Compare [required sources](../data/inventory.csv) with [received test events](../data/telemetry.csv).

| Source | Result | Owner |
|---|---|---|
| identity-gateway | Pass: event at 12:05 | IAM |
| endpoint-collector | Fail: last event at 11:40 | Endpoint Operations |
| cloud-audit | Fail: no event in fixture | Cloud Operations |

**Risk.** Missing or delayed telemetry may prevent detection rules from seeing activity in affected systems. Record a control exception for the two sources and ask their owners to determine whether the delay is at the source, forwarder or ingestion stage.

**Closure criteria.** Each owner produces a newly received, searchable test event with source ID and timestamp. The SOC confirms the detection pipeline sees it, and the risk owner records closure evidence. These are proposed actions for the lab scenario.
