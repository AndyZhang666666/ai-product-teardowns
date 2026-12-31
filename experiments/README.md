# 两份可复用的核对材料 / Verification notes

## 镜头对照 / Shot comparison

[分镜和编辑要求](../field-notes/seedance-cut.md) · [English](../field-notes/en/seedance-cut.md) · [CSV](shot-log.csv)

开拍前固定模型版本、时长、输入素材与预算，给同一场戏两组要求，各最多三条。把原片和相邻帧的版本留在自己的授权素材目录里。先给每条片子编一个不含条件的随机码，打乱顺序，评审只看编号和片段。下表由组织者保存，不把包含组别的表给盲评人。

Keep source assets local. Freeze the version, settings, cost limit and input clips. Assign anonymous clip IDs, shuffle and show reviewers only those clips. Keep the condition key away from the editor.

- `hand_ok` 单看手部动作能不能用。Judge the gesture in isolation.
- `joins_in / joins_out` 左右两处衔接是否都能用。Check the incoming and outgoing cuts separately.
- `accept_in_cut` 不改 A、C，剪辑师是否接受替换。Would the editor use this take with A and C unchanged?
- 用 1 或 0 记已看结果。空白是未测，技术失败单独写明。合格须四项均为 1。记录完整尝试成本、挑选时间和保留或丢失的表演细节，保留未成功的组。Keep failed clips and costs. Empty means untested. All four checks must pass for a usable clip.
- 把同一场戏当成一个配对单位。先按生成顺序找首条合格的尝试，再看截至这条累计花了多少。全未通过时写「预算内未完成」。One scene is a paired pilot. Do not treat six attempts at it as six independent scenes or infer a model-wide success rate.

## 文库 / Wenku

[原问题](../field-notes/wenku-again.md) · [English](../field-notes/en/wenku-again.md)

仓库根目录运行 `python3 experiments/wenku.py`。只用标准库，输出两组构造反例。Run locally with Python 3. All text and counts in this exercise are invented.
