# “I took a nap in the afternoon.” And then?

[Replay G18](https://andyzhang666666.github.io/llm-output-eval/runs/?lang=en) · [中文](../diary.md) · December 2026

That’s the end. The writer bought milk, bread and eggs, greeted a neighbor, made noodles and fell asleep. The same judge read this constructed diary three times.

| Coherence | How I read the comment | Overall |
|---:|---|---:|
| 4 | The timeline works. There is little dramatic purpose. | 2 |
| 1 | A list of unrelated daily activities. | 1 |
| 4 | A chain of actions, with little plot development. | 2 |

Every dimension got a 1 in the middle run. The model was following a rule I wrote.

An air purifier manual had scored 4.33 for coherence. Of course the instructions were coherent. You unwrap a filter, install it and turn on the machine. What could a writer do with that score?

I asked the judge to give non-narrative inputs the minimum across all five dimensions. The manual then scored 1 three times. A second change to missing dimensions went in at the same time. This comparison cannot separate their contributions.

**I had made “wrong rubric” and “poor writing” look identical.** Average the diary scores and tell the writer they got a 3. Which paragraph should they fix to reach 4? None of the three reviews could answer that.

Maybe these are field notes. Maybe this is an opening shot. Maybe a minute of boredom was deliberate. I’d keep the three comments intact and flag the purpose of the piece. If it’s an opening, I’d ask whether something happened before that nap which makes me want to wait until the character wakes up.

I wouldn’t pop up a genre question on every submission. Ask when the brief could actually reverse the feedback.

[Saved outputs](https://github.com/AndyZhang666666/llm-output-eval/blob/888532b7be546fa363ba8f26158227a369ce5ef8/validation/results/consistency.json#L4074-L4295) · [Try selecting the brief on E06](https://andyzhang666666.github.io/llm-output-eval/?sample=e06&dimension=structure&lang=en) · [All notes](../../README.en.md)

G18 is a read-only historical replay. The live brief selector is on a different sample, E06.
