# API authorization: technical research notes

## Scope

Defensive review and authorized lab work only.

## Technical analysis and remediation

Distinguish object ownership checks from permission to invoke a function. Enforce both at the server, deny by default, and regression-test role and ownership boundaries.

## Evidence and verification

Historical handover documents a role-matrix scanner, a correction to BOLA/BFLA classification, and expansion from 5 to 11 tests. Original source and CI results have not been re-verified.

Future verification should preserve sanitized test cases, expected and observed results, environment versions and remediation checks. No new test execution is claimed in these notes.

## Reference

- https://owasp.org/API-Security/
