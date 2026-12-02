# BOLA and BFLA: how to tell them apart and how to test them

Educational write-up. It uses a made-up order API and contains no real target.

## The difference

| | BOLA (broken object level authorization) | BFLA (broken function level authorization) |
|---|---|---|
| Question | Can I reach an object that belongs to someone else? | Can I call a function reserved for another role? |
| Example | `GET /orders/2` returns Bob's order to Alice | `DELETE /orders/2` works for a normal user |
| Fix | Check ownership on every object access | Check the caller's role on every function |
| OWASP API Security Top 10 (2023) | API1 | API5 |

The same endpoint can have both problems. Label them separately in a report, because the fix and the severity can differ.

## How to test with two accounts

1. Create user A and user B, and an admin-like account if the program allows it.
2. As A, create an object and note its id.
3. As B, request A's object by id. A `200` with A's data is a BOLA finding. A `403` or `404` is the correct behaviour.
4. As B, call functions that look admin-only. A success is a BFLA finding.
5. Repeat for list endpoints, exports, updates and deletes. Read and write paths are often checked differently.

Use only accounts you own. Do not touch real users' data.

## What a good fix looks like

- The check is in a shared place (a policy layer or middleware), not copied into each handler.
- Missing and foreign ids return the same response, so ids cannot be probed.
- Tests cover both owner and non-owner for each endpoint.

## The lab

[`labs/test_bola_ownership.py`](../labs/test_bola_ownership.py) has a vulnerable and a fixed handler for each case. The tests show the vulnerable read leaking Bob's order to Alice, the fixed read returning `404`, and the delete function needing an admin role.

## What to put in a report

- The two accounts used, and the request that showed the problem.
- The exact response difference between the owner and the other user.
- The impact in one sentence: what data can be read or what action can be taken.
- No data of other real users.
