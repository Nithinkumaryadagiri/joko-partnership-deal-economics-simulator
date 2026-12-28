# Partnership Deal Economics Simulator

Synthetic-data learning project built in December 2026 to practise skills for the Joko Business Associate Intern, Online Business application. All data are synthetic and generated in code. This is not Joko, client or production work, and it does not claim partnership negotiation experience.

## Purpose
Simulates synthetic partnership deal economics across commission and cashback share scenarios, with margin, break even orders and sensitivity, as modelling support for commercial discussions.

## Technologies
Python, Scenario Modelling, Margins, Sensitivity, Excel

## Architecture
```mermaid
flowchart LR
    A[Synthetic partner and campaign records] --> B[Validation and normalisation]
    B --> C[Core scoring and analysis rules]
    C --> D[Decision ready summary for commercial review]
    B --> E[Flags and audit trail]
    C --> F[Monitoring metrics and thresholds]
```

## Run
```bash
python3 main.py
python3 -m unittest -v
make test
```

## Design notes
- Deterministic standard library Python, no external data, credentials or network needed.
- Transparent rules and auditable outputs, so a reviewer can verify every figure by hand.
- Edge cases are flagged rather than silently dropped.

## Metrics and monitoring
Output completeness, flagged partner rate, decision counts and repeatability. In a real deployment: data freshness, conversion drift, cashback cost ratio, campaign guardrails and weekly review thresholds.

## Limitations
Synthetic distributions are simplified. Real use would need governed data extracts, partner definitions agreed with the business team, privacy review and human approval before any commercial action.
