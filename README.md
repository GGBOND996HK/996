# 小红书热点抓取与归类（MVP）

这是一个可本地运行的最小可用应用：
- 采集公开页面（或本地 HTML 文件）里的帖子信息
- 计算热点分数并排序
- 自动做主题归类与摘要
- 输出 JSON 报告

> ⚠️ 请务必遵守平台服务条款、法律法规及 robots 规则，仅采集允许访问的公开内容。

## 功能

1. **采集层（Collector）**
   - 支持 `http(s)` URL 列表采集
   - 支持本地 HTML 文件解析（便于离线调试）
2. **分析层（Analyzer）**
   - 热点分数：综合点赞/评论/收藏/分享
   - 主题抽取：基于中文关键词频次
   - 规则归类：美妆、穿搭、数码、旅游、美食、家居、职场、学习等
3. **输出层**
   - 生成结构化报告 JSON，方便后续接 BI、前端、数据库

## 快速开始

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m hotspot_app.cli \
  --input sample_data/posts.json \
  --output output/report.json \
  --top-n 20
```

## 输入数据格式（JSON 数组）

```json
[
  {
    "id": "post-1",
    "title": "平价抗老护肤实测",
    "content": "30天记录：A醇、胜肽搭配...",
    "tags": ["护肤", "抗老", "成分党"],
    "likes": 1200,
    "comments": 180,
    "favorites": 950,
    "shares": 66,
    "publish_time": "2026-01-10T10:00:00"
  }
]
```

## 报告结构（节选）

```json
{
  "generated_at": "2026-02-10T12:00:00",
  "top_posts": [...],
  "topic_summary": [
    {"topic": "护肤", "count": 13, "keywords": ["抗老", "成分", "早C晚A"]}
  ],
  "category_distribution": {
    "美妆护肤": 13,
    "穿搭时尚": 7
  }
}
```

## 后续可扩展

- 接入任务调度（Airflow/Celery）
- 接入向量检索做“相似爆文”推荐
- 增加情绪分析、舆情波动告警
- 增加 FastAPI + 前端仪表盘
