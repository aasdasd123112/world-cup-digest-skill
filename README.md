# 🏆 2026 世界杯赛事摘要 & 内容创作助手

基于 [world-cup-digest-skill](https://github.com/RogerioSobrinho/world-cup-digest-skill) 改造，适配中文用户和中国社媒内容创作。

## 功能

### 赛事数据
- 📊 赛事数据采集引擎（Python CLI）
- 🆓 免费公开数据源 / 可选付费 API
- 🔍 支持按日期、球队、对阵、实时筛选

### 中文赛事摘要
- ⚽ 单场比赛深度回顾
- 📅 每日赛事速报
- 📆 每周赛事回顾
- ⚡ 补课简报（30秒速通）
- 🔍 球队雷达分析
- 📊 小组形势分析

### 内容创作模板
- 🎬 短视频口播文案（抖音/快手/视频号）
- 📝 公众号长文
- 📱 小红书图文笔记
- 📢 微博快讯

## 快速使用

```bash
# 今日赛事速报
python3 "$SKILL_DIR/scripts/world-cup-fetch.py" --free --today --emit markdown --lang zh

# 指定日期
python3 "$SKILL_DIR/scripts/world-cup-fetch.py" --date 2026-06-12 --emit markdown --lang zh

# 按球队筛选
python3 "$SKILL_DIR/scripts/world-cup-fetch.py" --team "巴西" --emit markdown --lang zh

# 按对阵筛选
python3 "$SKILL_DIR/scripts/world-cup-fetch.py" --match "巴西 vs 摩洛哥" --date 2026-06-13 --emit markdown --lang zh

# 实时比赛
python3 "$SKILL_DIR/scripts/world-cup-fetch.py" --live --emit markdown --lang zh

# 诊断
python3 "$SKILL_DIR/scripts/world-cup-fetch.py" --diagnose
```

## 中国用户常用数据源

| 来源 | 类型 | 适用场景 |
|------|------|---------|
| 懂球帝 | 综合 | 赛事数据、赛后分析、球员评分 |
| 直播吧 | 综合 | 赛程、比分直播、赛后汇总 |
| 新浪体育 | 综合 | 赛事报道、中文评论 |
| 虎扑体育 | 社区 | 球迷讨论、情绪风向 |
| 咪咕/直播TV | 直播 | 视频回放、集锦 |
| 抖音体育 | 短视频 | 官方集锦、球星短视频 |
| 腾讯体育 | 综合 | 赛事转播、中文解说 |

## 2026 世界杯关键信息

- **开幕**：2026年6月11日（周四）— 墨西哥 vs 南非
- **小组赛**：6月11日 ~ 6月27日
- **决赛**：2026年7月19日 — MetLife球场，新泽西
- **参赛队伍**：48队（首次扩军）
- **举办国**：美国 🇺🇸 + 加拿大 🇨🇦 + 墨西哥 🇲🇽

## 改造说明

本项目基于 RogerioSobrinho/world-cup-digest-skill (v0.5.1) 改造：
- 所有模板中文化（去掉葡萄牙语）
- 默认语言改为中文（`--lang zh`）
- 新增中国社媒内容创作模板
- 补充中国体育数据源
- 输出格式适配中文阅读习惯
