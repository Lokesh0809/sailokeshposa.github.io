# Identity alert triage | Microsoft Sentinel practice

**Question.** Does one source IP fail against multiple accounts and later succeed against one of those accounts?

**Evidence.** [Synthetic sign-in events](../data/identity.csv). Within the ten-minute window, 198.51.100.10 failed against alex, blair and casey. It then succeeded for blair at 09:03 UTC. Alex's success used a different source IP and is outside this correlation.

**KQL.** Import with table name IdentityLab_CL and fields below, or adjust the names to your workspace schema.

```kusto
let events = IdentityLab_CL
| project ts=todatetime(ts_s), account=account_s, ip=ip_s, result=result_s
| where ts >= datetime(2026-01-05T09:00:00Z) and ts < datetime(2026-01-05T09:10:00Z);
let failures = events | where result == "failure";
let candidates = failures | summarize accounts=dcount(account) by ip | where accounts >= 3;
let failedAccounts = failures | summarize lastFailure=max(ts) by ip, account;
events
| where result == "success"
| join kind=inner candidates on ip
| join kind=inner failedAccounts on ip, account
| where ts > lastFailure
| project ts, ip, account, accounts
```

**Disposition.** Escalate as suspected account compromise. The source pattern supports a password-spray hypothesis. The fixture lacks MFA, device and session evidence. Request those fields, confirm account-owner activity and check proxy/VPN attribution before classifying it. Record the three affected accounts and the single correlated successful session in the handoff.
