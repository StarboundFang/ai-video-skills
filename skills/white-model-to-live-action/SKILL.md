---
name: white-model-to-live-action
description: Turn Blender white-model previs into photoreal AI commercial film deterministically: triptych character sheet lock, 2K first/last-frame gate, A/B tiered generation to halve billed seconds, 480P sample review then upscale. Use after blender-white-model-previs.
---

# 白模转实拍制片（N°13 蒸馏）

方法出处：Miller (@TuyetloanP81840)《66块一人拍高定TVC》，免费技能包 N°13 白模转实拍制片师，miliagent.com/library。本文件为方法蒸馏，非原文转载；参考文档与自动精剪脚本为原包文件，本地自用。作者实测账单（66元/1500积分拍40.5秒10镜）为其报告，平台价格以官方为准。

## 五条铁律
1. 先锁人衣再拍分镜：16:9 三联设定卡（正面全身+3/4侧身+肖像）+ 全片一字不改的风格锚（空间/光线/焦段/颗粒/负面词），不靠纯文字赌锁脸。80%人物情绪步态空间气场，20%产品质感，不一开始特写 Logo。
2. 先审 2K 首尾帧再跑视频：白模帧锁透视构图、设定卡锁脸锁衣双图生图。无五官入画的镜头必须写清正反朝向防误拍背影；尾帧可由首帧平滑推近生成。图便宜视频贵，首帧不对禁止往下跑。
3. A/B 分级省一半：按秒计费的视频参考模型把参考视频时长计入总时长。复杂运镜（环绕/俯降/跟拍/拉远）才传白模 MP4（A类）；固定/缓推/平跟只传首尾帧+设定卡（B类）。
4. 先 480P 样片拼粗剪，关单镜音频，五项审片（人物/服装/轨迹/手指闪屏/衔接）全过再批量转 1080P，不重新抽卡。
5. 节奏快慢分明：60秒平铺压到40-45秒，慢建立→快连切→情绪特写放慢→拉远留白。定剪后统一生成纯器乐配乐，提示词写乐器编制/速度/按秒情绪曲线，不写品牌与作曲家名防拒审。

## 后期
脚本自动精剪、字幕（宽字距极简英文字，只在节拍出现，抽帧查字幕区明暗避让）、响度均衡、同步分屏对照。本地脚本 scripts/auto_editorial_cut.py（ffmpeg）。

## 平台迁移
即梦：Seedream 设定卡首尾帧 + Seedance 全能参考（A）/纯首尾帧（B）。可灵：Kling Image 重绘 + 动作迁移（A）/首尾帧（B）。通用平台需双图参考生图 + 首尾帧或参考视频生视频。
