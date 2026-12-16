# AI Unit Economics And Cost Control

## Outcome Unit
- Successful task definition:
- Segment / Plan:
- Quality / Latency / Safety guardrails:

## Rate Evidence
- Provider / Exact model ID or version / Access eligibility:
- Processing tier / Context range / Input, cache read, cache write, output or other billing category:
- Billing unit / Currency / Region and surcharges / Verified at:
- Official source and table row/column; optional source ID, snapshot ID and hash:
- Historical or unverified fields / Sensitivity range:
- Changed field / Prior assumption / Linked decision / Recalculation and effect:

## Cost Stack
| Driver | Unit | p50 | p95 | Unit price | Cost / successful task | Owner |
|---|---|---:|---:|---:|---:|---|
| Inference | | | | | | |
| Retrieval / Storage | | | | | | |
| Tools / APIs | | | | | | |
| Retry / Failure | | | | | | |
| Human review / Support | | | | | | |

- All task costs including failures / successful tasks (undefined for zero successes):
- Per-task cost distribution including failures / predefined slices / missing outcomes:
- Paired replay recovered, regressed and new critical failures / rollback trigger:

## Forecast
| Scenario | Users | Tasks / User | Steps / Task | Model mix | Retry | Monthly cost | Gross margin |
|---|---:|---:|---:|---|---:|---:|---:|
| Base | | | | | | | |
| High usage | | | | | | | |
| Degradation | | | | | | | |
| Vendor / Model change | | | | | | | |

## Optimization Backlog
| Change | Saving | Quality risk | Latency | Effort | Validation | Rollback |
|---|---:|---|---|---|---|---|

## Guardrails
- Request / Account limits:
- Circuit breakers / Graceful degradation:
- Budget alerts / Owner / Cadence:
