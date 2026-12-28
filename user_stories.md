# User Stories

Priorities use **Must / Should / Could** for a first release. These stories describe a proposal, not a delivered store system.

## US1 — Find the sale

**As a store associate, I want to find the original sale so that I can check whether the item is eligible for return.**

**Priority:** Must

**Acceptance criteria:**

- Given a valid receipt or order reference, when I search, then the matching sale and item are shown.
- Given no match, when I search, then I see a clear message and a next step instead of an empty result.
- The search does not expose unrelated customer records.

## US2 — Check return eligibility

**As a store associate, I want to see the policy decision and reason so that I can explain the outcome consistently.**

**Priority:** Must

**Acceptance criteria:**

- Given the required sale and item details, when I check eligibility, then the workflow shows eligible or not eligible.
- If not eligible, the policy reason and available next step are shown.
- A policy exception can be sent for manager review rather than silently approved.

## US3 — Record the return

**As a store associate, I want to capture the reason and item condition so that the return record is complete.**

**Priority:** Must

**Acceptance criteria:**

- The associate records a reason, item condition, and requested refund or exchange.
- Required fields are checked before an eligible request is submitted.
- The system stores no payment credentials in the return record.

## US4 — Review an exception

**As a store manager, I want to review exception requests with their context so that I can make and record a decision.**

**Priority:** Should

**Acceptance criteria:**

- A manager can see the sale reference, reason, condition, and policy exception.
- The manager can approve or decline and add a decision reason.
- The decision and time are recorded against the return reference.

## US5 — Complete and track the outcome

**As a customer, I want a return reference and clear status so that I know what happened to my refund or exchange.**

**Priority:** Should

**Acceptance criteria:**

- An approved return receives a unique reference.
- Staff can see whether the refund or exchange is pending or complete.
- The customer receives a simple confirmation with the outcome and next step.

## US6 — Handle the returned item

**As an inventory team member, I want each returned item assigned a disposition so that stock records can be updated correctly.**

**Priority:** Should

**Acceptance criteria:**

- Staff select restock, inspect, or hold aside before closing the return.
- The selected disposition is visible on the return record.
- Inventory is updated only for dispositions that the retailer's policy allows to return to stock.
