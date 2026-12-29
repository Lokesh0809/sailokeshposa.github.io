# Privileged access review | ISO/IEC 27001 control testing

Personal audit exercise using fictional HR and identity evidence. The test focuses on access rights and privileged access management.

## Control and test procedure

At the review cutoff, every enabled privileged identity must have an active named owner, a documented business need and an approved grant. Emergency accounts require a designated custodian, recorded justification and a current test record.

Use the same cutoff for the privileged IAM export, HR status and approval register. Reconcile accounts using the stable identity ID. Review every row in the six-account exercise population and keep an evidence reference for each exception.

## Evidence and results

| ID | IAM status and role | HR or owner evidence | Approval evidence | Result |
|---|---|---|---|---|
| P01 | Enabled, Cloud Admin | Active employee | Current approval | Pass |
| P02 | Enabled, Support Admin | Active employee | Current approval | Pass |
| P03 | Enabled, Global Admin | Employee left before cutoff | Prior approval predates departure | Fail |
| P04 | Enabled, Billing Admin | Active employee | No approval in register | Fail |
| P05 | Enabled, Emergency Admin | Named custodian | Approved exception and current test | Pass |
| P06 | Enabled, Security Admin | Active employee | Current approval | Pass |

**Finding.** Two of six accounts failed. P03 creates immediate exposure because a departed worker retains an enabled privileged account. P04 lacks authorization evidence and requires owner review. The result applies to this six-account exercise population.

## Response and retest

| Exception | Action and owner | Evidence required to close |
|---|---|---|
| P03 | IAM removes privileged access, disables the account, revokes sessions and checks for related privileged grants. Security Operations reviews relevant activity since departure. | New IAM export shows no active privileged grant, plus session revocation record and activity review ticket |
| P04 | Application owner confirms business need. IAM removes the role pending approval if authorization cannot be established. | Dated approval with justification or an IAM export showing removal |

**Preventive action.** The IAM owner links the HR departure feed to offboarding, assigns an SLA, and tests a synthetic leaver from HR event through IAM revocation. The reviewer retests P03 and P04 and records the result before closing the finding.
