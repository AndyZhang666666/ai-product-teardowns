# Seedance 2.0 · The handshake works. Why did the door move?

[中文](../seedance-cut.md) · [Kling, September](../../teardowns/kling.md) · December 2026 · Proposed test

In the Kling review I tried a shot of two people shaking hands and walking toward a door. Hands or arms went wrong in three of four attempts. I staggered their entrances and the motion settled down.

That was a convenient escape. What if the handshake is the only thing that tells the audience the deal went through?

I had proposed a cheaper draft mode. For a shot that has already been chosen, I would first give the editor a way back to the cut.

| Shot | Blocking | Allowed change |
|---|---|---|
| A | Blue on the left, grey on the right. A door at the back right. | Locked |
| B | Two right hands clasp and release. Blue heads to the door first. | Repair the handshake |
| C | Blue exits. Grey shuts the door. | Locked |

The moving door is a failure I invented for this test. Shot B could look beautiful on its own. If it sends the editor back to reshoot A and C, marking the repair as a win would be perverse.

[Seedance 2.0’s product page](https://seed.bytedance.com/en/seedance2_0) describes image, audio and video references. I would give both conditions the same clip, boundary frames, model and budget. One request would simply ask for a natural handshake. The other would say which reference governs which part of the cut.

> Keep the camera and duration. Each person extends their right hand. They clasp once and release. Start from the last frame of A. Blue moves first toward the door at the back right to match C. Keep wardrobe, screen direction and the door where they were.

Three attempts per condition at most. Keep them in generation order. A blind editor watches B alone first, then the cut. Mark the clips that pass alone and fail in context. Include scenes that never yielded a usable take.

The first control I’d ship is **play in context**. Hold a key to compare the original and the candidate between the two locked shots. Nothing replaces the original until the editor accepts it. If the extra constraints take just as long to select and lose the actor’s hesitation, I would cut those controls. I’d keep playback and undo.

[Blank log](../../experiments/shot-log.csv) · [Protocol](../../experiments/README.md) · [Contents](../../README.en.md)

The four historical attempts belong to Kling. The scene details are fictional. This is a plan for Seedance, with no trial results yet.
