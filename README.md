# FinShield-Graph-V1: High-Stakes Fraud Investigation

## Environment Description
FinShield-Graph-V1 is a production-grade Meta Py OpenEnv environment designed to evaluate AI agents on complex financial investigation tasks. Unlike "toy" RL environments, FinShield simulates the high-stakes reality of a Tier-1 bank's anti-money laundering (AML) unit.

The environment features a hidden graph of **1,000+ accounts** and **10,000+ transactions**, with synthetic fraud patterns injected to mimic real-world criminal behavior:
- **Mule Accounts**: High-velocity transit points for illicit funds.
- **Peeling Chains**: Layering techniques where large sums are split into numerous small transfers.
- **The Ring**: Circular laundering cycles involving shell companies.

## Taint Score Mechanic
Inspired by the **FluxTrace** logic, the "Taint Score" is a calculated risk metric (0.0 to 1.0) that represents the probability of an account being involved in illicit activity. Agents can use the `calculate_taint_score(id)` action to run graph-traversal algorithms that detect proximity to known high-risk nodes or suspicious topological structures (like cycles).

## Spaces

### Observation Space
- `focus_node`: Detailed KYC and balance info for the account under inspection.
- `recent_transactions`: Outbound transfers from the focus node.
- `taint_score`: The risk metric for the focus node.
- `investigation_log`: History of actions in the current episode.

### Action Space
- `query_account(id)`: Inspect a specific account.
- `trace_outbound(id)`: Follow the money to downstream recipients.
- `calculate_taint_score(id)`: Run risk algorithms on a node.
- `freeze_account(id)`: Mitigate risk by locking the account.

## Tasks & Difficulty
1. **Surface Triage (Easy)**: Identify and freeze a single high-velocity mule.
2. **Peeling Chain Detection (Medium)**: Trace and dismantle a layering chain.
3. **The Ring (Hard)**: Map and freeze an entire circular laundering ring.

## Baseline Performance
| Model | Final Score (Avg) |
|-------|-------------------|
| GPT-4o | 0.85 / 1.0 |
| Claude 3.5 Sonnet | 0.82 / 1.0 |
| GPT-4 Turbo | 0.78 / 1.0 |

## API Endpoints
The environment is exposed via a FastAPI server on port 7860:
- `POST /reset`: Initialize the environment for a specific task.
- `POST /step`: Execute an action and receive observations/rewards.
- `GET /state`: Retrieve the full internal state (for debugging).

## Setup
```bash
docker build -t finshield-graph-v1 .
docker run -p 7860:7860 -e HF_TOKEN=$YOUR_TOKEN finshield-graph-v1
```
