# The 20% rule I would take out of my Wenku review

[中文](../wenku-again.md) · [Original, September](../../teardowns/wenku-ai.md) · December 2026

In September I wrote that a draft with less than 20% edited was probably usable. I even put the part about saving annotation work in bold.

I made up a museum notice for a sanity check. Groups must book ahead. Walk-ins with a ticket don’t have to. Deleting one Chinese character reverses the second rule. I then rewrote the notice as a message to a friend, keeping the opening days and the booking rules intact.

I divided character-level edit distance, including punctuation, by the longer string length. The one-character error scored **2.4%**. The version I would send scored **84.4%**. The original threshold would rate the dangerous one higher.

I still want to know if everyone rewrites slide six of the same template. That tells me where to look. I would also sample the drafts people download untouched. Give reviewers the source and ask them to circle any sentence that would cause someone to take the wrong action. Show them edit volume afterwards.

## Fifty new members paid through AI. What happened at the old download button?

Here are two invented ledgers. Each arm starts with 1,000 non-paying users. Count the first payment per person within the same window.

| Case | Control | AI checkout | Other treatment checkouts | Total lift |
|---|---:|---:|---:|---:|
| A | 80 | 50 | 80 | +5 pp |
| B | 80 | 50 | 30 | 0 pp |

The AI checkout reports 50 in both. The second is consistent with a channel shift. Aggregates can’t tell me who switched.

I would randomize before either entrance appears, keep the old path available and follow total first payments. Then I’d wait one renewal cycle and deduct refunds and generation costs. Flat first-week payments could still be interesting if people returned for a second document next month.

[Reproduce the two examples](../../experiments/wenku.py) · [All notes](../../README.en.md)

A thought experiment with Chinese text and invented counts. No new Wenku test or internal data.
