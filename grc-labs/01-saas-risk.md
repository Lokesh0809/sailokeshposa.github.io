# SaaS onboarding risk assessment | ISO/IEC 27005 practice

Personal GRC exercise using fictional vendor evidence.

## Decision and scope

A support team wants to adopt a SaaS ticketing platform that stores customer names, email addresses and ticket attachments. The decision is whether the service may use customer data. A sandbox using synthetic data is available.

## Evidence reviewed

| ID | Evidence supplied in this exercise | Finding |
|---|---|---|
| E1 | Sandbox configuration export: three local admin accounts; MFA enforcement disabled | Admin access does not meet the company's baseline |
| E2 | Vendor response: export action recorded; no sample event supplied | Export monitoring remains unverified |
| E3 | Draft contract: incident notification and deletion language still under review | Response and offboarding obligations are unresolved |

## Risk register

Training scale: likelihood and impact each range from 1 to 5. Their product determines priority: 12–25 high, 6–11 medium, 1–5 low. Scores are exercise assumptions.

| Risk | Scenario | Initial L × I | Treatment and owner | Closure evidence | Target L × I |
|---|---|---:|---|---|---:|
| R1 | Compromised admin credentials expose or modify tickets | 4 × 5 = 20 | IAM owner enforces SSO and MFA, removes routine local admin access, and approves a monitored recovery account | Config export, successful federated login, and blocked local sign-in test | 2 × 5 = 10 |
| R2 | A bulk export goes undetected | 3 × 5 = 15 | SOC owner validates export events and routes alerts to the incident queue | Synthetic bulk export creates a traceable alert containing actor, timestamp and action | 2 × 5 = 10 |
| R3 | Delayed notification or incomplete deletion increases exposure | 3 × 4 = 12 | Procurement and Privacy owner finalize notification and deletion obligations | Signed terms and documented deletion test or vendor evidence | 2 × 4 = 8 |

## Decision

Allow the synthetic-data pilot. Hold production onboarding until the three conditions are verified and the accountable business owner signs off on residual risk. Target scores are estimates pending validation. At launch, assign an owner and review date for each accepted residual risk.
