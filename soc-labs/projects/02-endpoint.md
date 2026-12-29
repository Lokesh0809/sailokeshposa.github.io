# Suspicious endpoint process chain | Splunk practice

**Question.** Which endpoint has a suspicious Office-to-PowerShell event, and what nearby activity needs investigation?

**Evidence.** [Synthetic endpoint events](../data/endpoint.csv). At 10:00 UTC, LAB-WS01 shows WINWORD.EXE spawning PowerShell. A later event on the same host and user shows curl.exe under PowerShell. LAB-WS02 has a separate Explorer-to-PowerShell event under an admin account.

**SPL.** Import the CSV with extracted header fields into index soc_lab, sourcetype endpoint_lab. Use an all-time search for the historical fixture.

```spl
index=soc_lab sourcetype=endpoint_lab
| where ts >= "2026-01-05T10:00:00Z" AND ts < "2026-01-05T10:10:00Z"
| search host=LAB-WS01 OR host=LAB-WS02
| sort 0 ts
| table ts host user parent process alert
```

**Disposition.** Prioritize LAB-WS01 for investigation. The later event provides a lead only: request process IDs, command-line details, destination logs and document provenance to establish lineage and impact. Follow the team's endpoint isolation policy if evidence reaches its containment threshold. Validate the LAB-WS02 admin context independently before closing it.
