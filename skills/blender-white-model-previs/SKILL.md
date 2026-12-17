---
name: blender-white-model-previs
description: Blender white-model previs (Previs) for AI commercial video: lock camera, space, blocking and light in free white-model before paying for video generation. Use for multi-shot TVC, outfit/fashion films, complex camera moves, two-person axis work.
---

# Blender 白模预演（N°12 蒸馏）

方法出处：Miller (@TuyetloanP81840)《66块一人拍高定TVC》，免费技能包 N°12 Blender 3D 导演台，miliagent.com/library。本文件为方法蒸馏，非原文转载；示例脚本与参考文档为原包文件，本地自用。

## 核心判断
纯文字生成多镜头必漂移：空间、脸、服装、机位速度全对不上，失败只能付费重抽。白模把最贵的试错挪到 0 成本阶段：改机位在 Blender 里几秒钟，进视频模型重抽是真金白银。

## 流程
1. 先出分镜调度表再写代码：每镜焦段、机位高、轨迹、时长、人物走位。
2. 通道 A 零配置：AI 生成自包含 Python 脚本，粘进 Blender Scripting 运行，约 20 秒出 1080P 白模 MP4 + 首尾帧 PNG。通道 B：Blender MCP 实时改机位看截图。
3. 场景克制：极简建筑几何体、两端封墙（防露默认天空）、一道低角度平行光出斜光带、真实比例人偶（约1.76m，肩线/下摆/发髻区分正反）。
4. 锁 Workbench 引擎开阴影轮廓，禁用 Cycles/EEVEE 防卡死轻薄本。
5. 白模阶段零成本审图改构图：偏航角、手臂方向、头顶留白（眼睛落三分线），改完才交下游。

## 运镜库（实测模板见 references/）
高空俯降建立空间、120°环绕首次露脸、低机位穿柱侧跟、窗边固定肖像、细节缓推、迎面后退跟拍、低仰角缓升、眼部特写慢推、背侧步入光影、大摇臂高升拉远收尾。

## 坑
- Blender 5.x 视频输出设置位置变了，旧脚本报错先查版本护栏。
- MCP 重建场景不能恢复出厂设置，会清插件断连接；只清物体与集合。
- 白模越克制下游越听话，不建写实贴图。

## 不适用
单人坐姿口播、静态特写、纯氛围空镜、强抽象超现实——直接 2D 生成更划算。
