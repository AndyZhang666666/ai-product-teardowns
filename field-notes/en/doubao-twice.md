# Should I ask Doubao to do the arithmetic again?

[中文](../doubao-twice.md) · [September essay](../../teardowns/doubao.md) · December 2026

In September I suggested a second pass by the same model. I said it would double the cost and catch most arithmetic errors. I had measured neither. Token counts change between passes. Seeing a text judge disagree with itself gave me no estimate of how often it would correct a calculation.

Here is a fresh example. A shop had 100 paying members at the end of 2023 and 121 at the end of 2025. What was the compound annual growth rate?

Take the square root of 1.21 and subtract one. That gives 10%. Count three column headers instead of two intervals, use a cube root, and you get a perfectly tidy 6.56%. A calculator will confirm the second answer too, given the wrong interval.

I’d spend the space I had reserved for a “verified” badge on this line.

**100 → 121　/　End of 2023 → end of 2025　/　Two intervals**

If the first count came from the start of 2023, change that one word. Now 6.56% makes sense. Let the reader inspect those dates and the formula do the arithmetic. When the source only gives years, label the assumption.

For a real comparison I would separate extraction errors, interval errors and arithmetic errors. Mix in initially correct answers. Count repairs, correct answers damaged and extra time per repair. I left the second count out entirely last time.

[The text evaluation I cited](https://github.com/AndyZhang666666/llm-output-eval/blob/888532b7be546fa363ba8f26158227a369ce5ef8/validation/judge-validation.md) · [All notes](../../README.en.md)

The shop is fictional. Neither figure is a recorded Doubao answer.
