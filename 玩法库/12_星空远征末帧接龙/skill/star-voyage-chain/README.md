# 星空远征末帧接龙 Skill 使用说明

把一次升空远征做成 60 秒连续感长镜的制作流程：节奏弧与六段高度表先行，6 段各 10 秒图生视频只传上一段最后一帧接龙，高度/距离 UI 由脚本逐帧渲染叠加，物理失效时 UI 乱码/UNKNOWN 不编数字，硬拼成精确 60.000 秒。另含 30 秒城市低飞刺激变体。

## 安装

将整个 `star-voyage-chain` 文件夹复制到 Codex 的技能目录，保留 `SKILL.md`、`references`、`scripts`、`assets` 子目录。开启新对话，用 `$star-voyage-chain` 调用，并先定四件事：低空起点内容、六段高度表与单位、节奏弧与每段唯一事件、终点与物理失效点。

## 目录

- `SKILL.md`：主流程（开工四件事、提示词固定写法、刻度诚实原则、造型锁与缩点对策、变体、验收门）。
- `references/star-voyage-case.md`：定版案例全实录（v1 湖面版、v2 城市-月球版为何被否，v3 虫洞黑洞版如何定版，及 30 秒刺激变体）。
- `references/segment-prompts.md`：v3 六段提示词英文原文＋变体三段要点。
- `scripts/extract_last_frame.sh`：提取上一段最后一帧（接龙唯一参考图）。
- `scripts/make_altitude_hud.py`：逐帧渲染高度 UI（分段计速＋单位切换＋失效段乱码/UNKNOWN，改案例改文件头三张表）。
- `scripts/overlay_hud.sh`：把 UI 帧序列叠到成片右侧并锁 60 秒。
- `scripts/concat_exact_60s.sh`：六段流复制硬拼＋`-frames:v 1440` 锁帧。
- `scripts/verify_frames.sh`：final／gate／ui 三种校验抽帧。
- `assets/example-stills/`：案例静帧（城市峡谷、UFO 接触、黑洞吸积盘，均带 UI 的成片抽帧或段内帧）。

## 环境

图生视频工具（单次上限 10s）、FFmpeg、Python 3＋Pillow。安装只提供流程与脚本，不会自动生成视频。
