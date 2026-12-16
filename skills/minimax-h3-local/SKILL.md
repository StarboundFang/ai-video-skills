---
name: minimax-h3-local
description: MiniMax H3 本地免费跑通避坑：8条假秘籍打脸、按显卡选引擎、治蜡像脸假口型木偶演技三步口诀、3D控镜长镜底线。源自方知微 (@superfang119) 169篇真机实测合集提炼，数据为作者同种子实测自述。
---

# MiniMax H3 本地跑通

## 8条假秘籍→真相（作者同种子实测）
1. 「至少24G显存」假：tela v0.5.17 把768p压进3GB显存+8GB内存；ComfyUI挂Mie-Tela改fold开关6G卡吃5.78G免练换景。
2. 「多写slowly/gently动作自然」假：慢词是演技催眠药，73%站桩木偶脸源于它；删慢词+15KB引导向量动作幅度+61%。
3. 「导演色卡+free from environmental color cast保肤色」假：带字色卡召唤伪汉字，免色偏词架死白平光出蜡像脸；裁黑边真剧照+4:1侧逆光+后期FFmpeg分离调色。
4. 「写no music/Do not speak」假：CFG1.0否定词50%+反向触发；写non_diegetic_music: N/A+闭口状态动作词。
5. 「Depth深度图权重拉满」假：硬边归零脸蒙灰；高反差线框图+只锁前15%步数。
6. 「768p特写直接2x超分」假：胶片颗粒皮肤扩散超分炸树皮纹；低分翻新与听声修脸分开处理。
7. 「超15秒必闪回」假：12G卡滑窗4分钟直出30秒一镜到底；连拍50段亮度防衰减有解。
8. 「没N卡/Mac只能云端」假：A卡h3-ncnn-vulkan单文件；Mac16G+装Phosphene MLX桌面端。

## 按显卡选引擎
- 3-6G老卡：tela流式卸载（虚拟内存页面文件32GB+）；ComfyUI+Mie-Tela fold开关。
- 8G入门卡（3070/4060）：FreeVideo一键安装器（8G显存+16G内存直跑）；求速度tela+DWD零VAE。
- 12G甜点卡：tela主力或ComfyUI+CodecOPSD多参考提速；30/40系INT4/INT8，50系NVFP4。
- 16G进阶：ComfyUI+Geiru连拍防发暗+免LoRA换人+听声修脸。
- 24G+工作站：tela动作向量+3D控镜+全自动分场翻新。
- A卡/Mac：h3-ncnn-vulkan / Phosphene。

## 治蜡像脸假口型木偶演技三步
1. 清毒去平光：禁带字色卡、删slowly/gently/免色偏词；无字剧照+4:1有源侧逆光，皮肤哑光。
2. 锁声拉动作：露脸对白镜连48kHz纯音频引导（只连audio不叠image槽位）；动作僵叠动作引导向量。
3. 分离调色不重渲：前端保自然肤色，重风格偏色后期FFmpeg colorbalance锁中间调，CPU秒完零显存。

## 3D控镜长镜底线
- 输入参考严格锁24fps，误喂帧率导致慢放变调。
- 单镜帧数网格73/90/107/124；长链对齐防音频底噪。
- 线框图只锁前15%步数松手。
- 后期统一48kHz封装；粗颗粒特写不进普通扩散超分。
