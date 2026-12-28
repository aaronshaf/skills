# Findings schema

Combine results from all read-only prompts into **one list**. Deduplicate findings with the same root cause. Sort by severity, then by strength of evidence. Return at most 10 findings unless the user asks for more.

| Field | Required value |
| --- | --- |
| `severity` | `critical`: active data loss, security breach, or outage; `high`: major user-facing failure or significant risk; `medium`: limited incorrect behavior or meaningful waste; `low`: minor cleanup or optimization |
| `file` | Target-repo path plus line or symbol, e.g. `src/orders.ts:42` or `src/orders.ts#submit`. For non-file findings, name the affected policy rule, session, issue, or other item. |
| `evidence` | Observed behavior, input, measurement, or code path. Mark hypotheses and estimates; redact secrets and private data. |
| `suggested_fix` | Smallest concrete action and, if useful, how to verify it. |
| `follow_up_prompt` | Exact prompt `id` from `index.json` that implements or further investigates the fix, optionally with a mode or lens; use `null` if none applies. |

Use a Markdown table with these five columns, or JSON:

```json
{
  "findings": [
    {
      "severity": "high",
      "file": "src/orders.ts#submit",
      "evidence": "A repeated request creates a second order.",
      "suggested_fix": "Add a unique idempotency key and a regression test.",
      "follow_up_prompt": "improve/bugs"
    }
  ],
  "coverage": "Prompts run, scope inspected, and anything not checked."
}
```

Include brief coverage notes after a Markdown table. Keep task-specific details, such as layer-review checkpoints or CI diagnosis, in a short note without creating separate findings lists. If nothing is found, return an empty list and state coverage.
