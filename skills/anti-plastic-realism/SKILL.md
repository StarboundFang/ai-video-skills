---
name: anti-plastic-realism
description: 干掉AI女生塑料感：删8K等黑名单词换手机物理瑕疵词、不均匀环境光、皮肤血色SSS、随手拍构图、基准锚点锁脸、10秒后期降级。源自 xiaolu (@TanyaLopezmila) 拆 YouTube 写实工作流长文提炼。
---

# 反塑料感写实

## 真实感拐点：主动降级
塞 8K/ultra-realistic/masterpiece/flawless skin/studio lighting，模型权重被拉向商业影棚精修数据集，结果过度磨皮+假对称+塑料高光。真实感发生在主动给画面降级时。人脑判真假看的不是清晰度，是不完美的真实毛边。

黑名单词立刻删：8K、hyperdetailed、masterpiece、flawless skin、perfect symmetry、Unreal Engine、studio lighting、airbrushed。
换物理瑕疵词：
- 镜头：shot on iPhone front camera、raw unedited social media snapshot、casual framing、slight hand tremor blur
- 皮肤毛发：natural skin micro-texture、visible pores、subtle vellus hair、natural skin oils、stray loose hairs、slight facial asymmetry
- 光线：uneven ambient indoor lighting、soft overcast window daylight、warm dim bedside lamp glow、subtle low-light CMOS digital grain

## 三个底层开关
1. 不均匀环境光：白天阴天侧窗柔光一侧亮一侧柔影；晚上只开3200K暖台灯或屏幕微光，暗部留高感噪点。影棚光无阴影一眼假。
2. 皮肤血色与SSS：眼下鼻翼脸颊微弱暖红+自然油光，写 soft subtle under-eye blush、natural skin warmth、realistic skin highlights。
3. 随手拍构图：不写 professionally at camera，写生活抓拍状态（托腮歪头、喝完冰美式前置自拍、窝沙发斜看镜头）。

## 路线选择
- 轻量起号：FLUX/OpenArt/Midjourney cref/Nano Banana，参考图锁脸+手机提示词直出。
- 精修可控：ComfyUI两阶段——底图写实LoRA权重0.6-0.8、CFG压2.5-4.0（高CFG拉成塑料油画）、Euler采样；第二阶段FaceDetailer/SUPIR补毛孔绒毛眼神光，锐化克制。别指望一步出极致毛孔。

## 锁脸三硬动作
1. 人脸基准锚点：1080p中性自然光正脸标准图（进阶补3/4侧+全侧三视图），全账号唯一人脸锁。
2. 只换场景不换脸：真实生活参考图+基准脸图，1:1保留姿势光线环境只换脸，保留小痣等恒定细节。
3. 废片淘汰线：五官漂移/手指怪/皮肤泛油光直接删，质感是删出来的。

## 10秒后期降级
加8-12点胶片颗粒；拉低5-8点清晰度抹边缘硬锐化；压一点高光模拟手机曝光宽容度。
