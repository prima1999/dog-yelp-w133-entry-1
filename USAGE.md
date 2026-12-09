# Usage rows — builder session

- Builder agent_id: c7aa62cc-517c-488e-ab14-20f57a816c98
- Query: SELECT agent_id, message_id, input_tokens, output_tokens, created_at
  FROM agent.agent_message_token_usage
  WHERE agent_id = 'c7aa62cc-517c-488e-ab14-20f57a816c98' ORDER BY created_at ASC
- Result at build time: 0 rows — Muse writes a subagent's usage rows only once
  its run completes, so the finisher (top-level agent) attaches this session's
  rows with --muse-usage at bundle time, per the kit's RULES.txt.
- Rows (to be attached by finisher):
  (none yet — see above)
