---
name: endfield-kb
description: "Query the bundled Arknights: Endfield codex knowledge base (kb `endfield`, 7,444 pages): operators, items, gear, weapons, events, enemies, base building, gacha, data dictionaries. Use when asked about 终末地, 塔卫二, 管理员, 明日方舟终末地, a character, item, drop, recipe, resistance or gacha rule."
metadata:
  display_name: Endfield codex
  display_name_zh: 终末地百科
  summary: How to search the bundled Endfield wiki
  summary_zh: 查包里那份终末地百科
---

# 终末地百科

这个技能查询本机知识库 `endfield`，是《明日方舟：终末地》的百科数据，七千四百余篇，来自终末地 Wiki（fz.wiki）。

## 先查

用知识库搜索，`kb` 写 `endfield`：

- `kb_search {"query": "<名字或关键词>", "kb": "endfield"}`
- 命中以后用 `kb_read {"kb": "endfield", "path": "<命中的 path>"}` 读全文；长文档用 `page` 翻。

一次查不到时换一种写法：官方名、别名、`<分类>_<名字>`（文件名前缀是分类，例如 `物品_`），或者只留名字里的关键词。

## 查「有哪些」

先读该目录的 `_索引.md`（用 `kb_search` 搜「_索引」拿 path），索引里每行是一个条目名，再按名字读具体文档。

## 目录

| 目录 | 内容 |
|---|---|
| `17_剧情与档案` | 塔卫研报：敌人词典、富文本词典、基本概念、技能动作帧等数据 |
| `02_物品` | 材料、消耗品、礼物、食谱、任务物品 |
| `15_影片与PV` | PV、干员叙事、过场动画、引导影片 |
| `99_其他` | Baker 社交系统、维基维护页 |
| `12_养成与教学` | 教学记录、教程、培养总览、信赖度 |
| `03_装备` | 装备、精锻助剂、护甲、配件 |
| `13_蚀刻章与成就` | 蚀刻章、奖章、成就 |
| `16_游戏动态` | 新闻与公告 |
| `06_活动` | 版本活动、签到、通行证 |
| `08_基建与工业` | 基建、工厂建筑、工业计划 |
| `07_敌人` | 敌人与抗性 |
| `10_卡池与寻访` | 卡池与寻访规则 |
| `19_玩法与模式` | 副本、危机合约、蚀像寻遗等 |
| `04_武器` | 武器与星级分类 |
| `01_干员` | 干员档案、职业、星级 |
| `11_商店与货币` | 商店、货币、凭证 |
| `09_地区与探索` | 地区、地图、能量淤积点 |

## 这个库里没有的

为了只放可以公开转发的部分，任务（剧情对话全文）、PRTS 记录（游戏内文档全文）和森空岛的条目都没有收录。问到剧情原文、任务对话或者森空岛档案时，直接说这个库里没有，不要编。

## 回答时

- 数字、掉落、抗性、时间写文档里的原话，别自己补；文档写着「待补充」就照实说没有。
- 引用时带文档名，需要时给出 `来源：` 那一行的链接。
- 内容来自玩家维基，可能落后于线上版本；版本相关的问题加一句以游戏内为准。
