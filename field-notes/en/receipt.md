# Can you grade these two tickets from a screenshot?

[Replay T102](https://andyzhang666666.github.io/agent-bench/?lang=en) · [中文](../receipt.md) · December 2026

| Ticket field | Direct | With recovery |
|---|---|---|
| Team | After-sales | After-sales |
| State | Open | Open |
| New notes | One, waiting for photos | One, waiting for photos |
| Version | 2 | 2 |

I left one row out. The first run stops at unknown. The second says the update went through.

The database had committed the change when I simulated a lost response. As the evaluator, I can open both databases. The agent saw a timeout.

Two tempting responses bother me. A red retry button could add the note twice. A green check after reloading the ticket is subtler. Suppose the colleague at the next desk took the same call and pasted the same standard reply. The ticket looks right. Can you tell whose request wrote the line?

## Check this operation

The recovery run looked up the original operation ID, compared the ticket, team and note and read the ticket again. While the receipt is missing I’d show the operator this message.

> Still waiting for confirmation. Check this request before submitting again.

My favorite test reports success first, then produces a valid receipt. Right ticket, right evidence, wrong order. The operator could have passed the answer to the customer before the evidence arrived.

A final screenshot can’t settle that. What did the agent know **when it made the claim**?

[Events](https://github.com/AndyZhang666666/AndyZhang666666.github.io/blob/f8cb61ecdc07010abd584041f7cbd140de588ceb/agent-bench/samples/examples.json) · [Recovery tests](https://github.com/AndyZhang666666/AndyZhang666666.github.io/blob/f8cb61ecdc07010abd584041f7cbd140de588ceb/agent-bench/tests/test_recovery_grading.py) · [All notes](../../README.en.md)

Independent scripted sandboxes, zero model calls. The colleague is a counterexample. No concurrent edit occurred in this trace.
