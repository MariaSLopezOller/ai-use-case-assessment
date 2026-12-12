# AI use-case assessment

Which AI should a company build, and with which controls?

This project scores 13 analytics and marketing use cases on value, feasibility and risk, places each one in a decision quadrant and lists the controls it needs before work starts. The risk score includes the EU AI Act tier of each case, GDPR and consumer law.

It is the first gate of AI governance: the point where a company decides what goes ahead, under which conditions, and what does not.

Portfolio exercise, not legal advice.

## Why I built it

I am preparing for the IAPP AIGP (Artificial Intelligence Governance Professional) certification, and this project is part of that preparation. It puts into practice two things I studied separately:

- the prioritisation frameworks from MIT xPRO's "Designing and Building AI Products and Services" (AI impact matrix, value versus risk), where I received an exemplary assignment award;
- the risk-based approach of the EU AI Act, the NIST AI RMF (MAP function) and ISO/IEC 42001 (AI risk and impact assessment).

Product people usually score value. Compliance people usually score risk. A use-case review needs both in the same table.

## Result

| Decision | Use cases |
|---|---|
| Build now | Churn prediction, B2B lead scoring, LLM customer service chatbot, marketing mix model, dynamic pricing in travel, product recommendations, RFM segmentation |
| Govern first | CV screening, buy-now-pay-later eligibility, AI nutrition coach |
| Quick win | Generative product copy and images, GA4 tracking anomalies |
| Do not build | Emotion detection in call centre recordings |

Most marketing AI can go ahead with light controls. The cases that look like marketing but decide about people (screening candidates, granting credit at checkout) need the full high-risk regime first. Emotion recognition at work is a prohibited practice.

The interactive report is in `report/index.html`: a value versus risk chart, the full table and one card per case with its controls.

## How it works

```
use_cases.csv        the 13 cases: scores, AI Act tier, other rules, controls, rationale
assess.py            computes the quadrants and writes report/index.html
docs/method.md       axes, scales, quadrant rules and AI Act dates
docs/ai-act-map.md   each case with its articles and controls
```

Run it:

```
python assess.py
```

Python 3.9 or later, no dependencies. To assess your own use case, add a row to `use_cases.csv` and run the script again.

## Scoring

Each case gets 1 to 5 on:

- **Value:** what the business gets if it works.
- **Feasibility:** data, technology and team available today.
- **Risk:** the highest of the AI Act tier, GDPR exposure, the cost of an error and reputation.

Quadrants: value 4-5 with risk 1-3 is *build now*; value 4-5 with risk 4-5 is *govern first*; value 1-3 with risk 1-3 is a *quick win* if feasibility is 4-5, otherwise *later*; low value with high risk, or any prohibited practice, is *do not build*. Details in `docs/method.md`.

## Dates (checked December 2026)

- Prohibited practices and AI literacy: since 2 February 2025.
- Transparency duties (art. 50): since 2 August 2026.
- High-risk systems in Annex III: from 2 December 2027, after the Digital Omnibus (Regulation (EU) 2026/1744).

## Limits

- The scores are my judgement on generic versions of each use case. A real assessment scores the specific system, its data and its users.
- Legal references were checked in December 2026. Laws and guidance change: check the current text before relying on them.

## Licence

MIT
