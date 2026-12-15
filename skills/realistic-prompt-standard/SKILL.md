# 写实真人生成提示词标准


## 1. 写实风格关键词（必加）

每条写实提示词都要带上：

`photorealistic, shot on Sony A7S III, 35mm lens, shallow depth of field, natural skin texture, film grain, 8K, RAW photo`

## 2. 描述真人细节，而不是泛称

不要写「一个男人」「一个女人」。要写具体的人：年龄、族裔、面部特征（胡茬、细纹等）、穿着、所处位置、光线方向、微表情。

- ❌ 差：一个男人在办公室里说话
- ✅ 好：一位 30 多岁的亚洲男性，留着短胡茬，穿着一件灰色针织衫，坐在窗边，自然光从左侧打在脸上，额头有轻微细纹，说话时嘴角微微上扬

## 3. 控制镜头（AI 最需要约束）

提示词里明确写机位与景别，从中选用并写死：

- 机位运动：static shot（固定机位）/ slow push-in（缓慢推近）
- 景别：medium shot（中景）/ close-up（特写）
- 角度：eye-level（平视机位）

## 4. 明确动作节奏

不要写「他在动」。动作要缓慢、具体、成串，带起止与神态：

- ❌ 他在动
- ✅ 他缓慢地转过头，眼睛看向镜头，嘴角带笑，右手轻轻抬起又放下，全程动作流畅自然

## 5. 负面词（避开 AI 味，每次必带）

`avoid: plastic skin, overly smooth face, extra fingers, distorted hands, cartoonish, unnatural movement, glossy texture`

## 执行说明

- 生成后仍按既有 QC 流程逐帧检查，提示词达标不等于成片达标。
