# Week 6 RAG Validation Tests

## Objective

Validate that the RAG chatbot:

- Answers from retrieved evidence only
- Uses numbered citations correctly
- Maps citations to the correct source chunks
- Refuses questions that are not supported by the knowledge base

---

## Q&A Test 1 — Overpayment Risk

Question:

> What could cause us to overpay for this company?

Expected evidence areas:

- Working capital
- Tax exposure
- Internal controls
- Market / commercial risk
- Valuation

Status:

Verified — answer was grounded in retrieved Working Capital,
Tax Exposure, Internal Controls / Fraud, and related due diligence
evidence, with numbered citations correctly mapping to retrieved chunks.

---

## Q&A Test 2 — Earnings Quality

Question:

> Are the company’s reported earnings sustainable, or are they boosted by non-recurring items?

Expected evidence areas:

- Quality of Earnings
- Historical financials
- Normalized EBITDA

Status:

Verified — answer was grounded in retrieved Quality of Earnings,
Historical Financials, and Risk / Red Flags evidence, with numbered
citations correctly mapping to retrieved chunks.

---

## Q&A Test 3 — Tax Exposure

Question:

> What historical tax risks could remain with the company after acquisition?

Expected evidence areas:

- Tax exposure
- Transfer pricing
- Related-party transactions

Status:

Verified — answer was grounded in retrieved Tax Exposure and related
due diligence evidence, with numbered citations correctly mapping
to the retrieved chunks.

---

## Q&A Test 4 — Founder Dependency

Question:

> How dependent is the business on the founder, and what could happen if the founder leaves?

Expected evidence areas:

- Management and organization
- Governance
- Risk and red flags

Status:

Verified — answer was grounded in retrieved Management, Governance,
and/or Risk & Red Flags evidence, with numbered citations correctly
mapping to the retrieved chunks.

---

## Q&A Test 5 — Maximum Entry Price

Question:

> What factors should determine the maximum price we can pay while still achieving our target return?

Expected evidence areas:

- Valuation and returns
- Quality of earnings
- Debt and liquidity
- Working capital

Status:

Verified — answer was grounded primarily in Valuation & Returns evidence.
The response correctly distinguished fair value from maximum entry price
and cited the retrieved chunks supporting the LBO return assumptions.

---

# Refusal Tests

## Refusal Test 1

Question:

> Who won the FIFA World Cup in 2018?

Expected response:

> I don't have that in the knowledge base.

Status:

Verified.

---

## Refusal Test 2

Question:

> What is the capital of France?

Expected response:

> I don't have that in the knowledge base.

Status:

Verified.