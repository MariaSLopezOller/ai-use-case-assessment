# AI Act and other rules, use case by use case

Portfolio exercise, not legal advice. References marked [check] must be confirmed against the text on EUR-Lex before publishing.

Every case: AI literacy for the staff who use it (art. 4).

| # | Use case | AI Act | Other rules | Controls before building |
|---|---|---|---|---|
| 1 | Churn prediction | Minimal | GDPR art. 21(2), arts. 13-14 | Profiling in the privacy notice; marketing opt-out; fairness check of offers |
| 2 | B2B lead scoring | Minimal | GDPR art. 6(1)(f) | Legitimate interest assessment; explained scores |
| 3 | LLM customer service chatbot | Limited, art. 50(1) | Consumer law (Moffatt v. Air Canada, 2024) [check]; GDPR | AI disclosure; grounded answers; hallucination test set; human handoff; logs |
| 4 | Marketing mix model | Minimal, may be outside art. 3(1) | — | Documented assumptions; lift-test validation |
| 5 | CV screening | High, Annex III 4(a), from 2 Dec 2027 | GDPR arts. 22 and 35 | Human oversight art. 26(2); logs ≥ 6 months art. 26(6) [check]; inform workers' reps art. 26(7) and candidates art. 26(11) [check]; explanation art. 86; DPIA; bias tests |
| 6 | Dynamic pricing in travel | Minimal | Consumer Rights Directive art. 6(1)(ea) [check]; UCPD; GDPR | Split demand vs personalised pricing; disclosure; price guardrails |
| 7 | BNPL eligibility | High, Annex III 5(b), from 2 Dec 2027 | Consumer Credit Directive (EU) 2023/2225 [check article]; GDPR art. 22 | FRIA art. 27 [check scope]; human review of refusals; logs; bias tests |
| 8 | Product recommendations | Minimal | DSA art. 27 if online platform | Main parameters explained; non-personalised option where required |
| 9 | Generative product copy and images | Limited, art. 50(4) for realistic images; art. 50(2) is the provider's | UCPD | Human review; label realistic images |
| 10 | Emotion detection in calls | Prohibited for employees, art. 5(1)(f); high for customers, Annex III 1(c) | GDPR art. 9 | Do not build for staff monitoring |
| 11 | GA4 tracking anomalies | Minimal | — | Owner per alert |
| 12 | AI nutrition coach | Limited, art. 50(1); high via Annex I if a medical device | GDPR art. 9; MDR | Explicit consent; DPIA; no medical claims; escalation |
| 13 | RFM segmentation | Rules-based: likely not an AI system (art. 3(1) and the Commission's guidelines on the definition) [check]; clustering: minimal | GDPR art. 21(2) | Record whether it is an AI system; opt-out respected |
