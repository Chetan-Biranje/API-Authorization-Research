# Research protocol: API Authorization Research

Status: planned reproducibility work; AI-assisted protocol, not historical evidence or a completed experiment.

## Research question
Do server-side object ownership and role checks independently reject unauthorized access?

## Method and scope
Build an offline policy function using synthetic users, resources and roles. Test owner access, cross-owner denial, administrator access and unknown-role denial.
Only owned or explicitly authorized environments. Default to offline fixtures; never use production credentials or third-party private data.

## Required evidence
A policy matrix and unit-test log; distinguish object-level and function-level denials.
Record tool versions, date, environment, expected and actual results, limitations and independent retest status. Keep confidential evidence outside the public repository.

## Acceptance criteria
- Positive and negative controls are documented.
- A second run reproduces the result.
- Remediation has a corresponding regression test.
- Unverified hypotheses are labeled as such; no CVE, bounty or impact claim without evidence and authorization.

## Reference to consult
OWASP API Security Top 10. Reference listed for further reading, not a claim of completed review.

## Publication checklist
- [ ] Recover original material and confirm rights to publish.
- [ ] Implement or recover a synthetic lab.
- [ ] Execute and record tests.
- [ ] Review secrets, identifiers and disclosure permissions.
- [ ] Publish reviewed results and limitations.
