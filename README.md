# 旅行规划 Agent

使用 Deep Agents 将自然语言需求分派给地图、铁路出行和行程汇总子智能体，输出中文旅行计划。仓库提供命令行和同源 FastAPI 网页两种入口。

## 本地启动

需要 Python 3.11 或以上版本及 uv。地图脚本还需要 Node.js。进入项目目录后执行：

```bash
cp -n .env.example .env
uv sync --locked
```

在本地 `.env` 填写模型名和密钥。地图查询使用 `AMAP_WEBSERVICE_KEY`。如有可用的铁路查询 MCP，可配置 `RAIL_MCP_URL`。未配置时，铁路子智能体提供一般出行建议。

```bash
uv run python app.py "从北京到天津，两人周末一日游，预算 800 元"
uv run uvicorn api.agent_service:app --host 127.0.0.1 --port 8000
```

网页入口为 `http://127.0.0.1:8000/index`。若同时运行 SupplyMind，可将旅行 Agent 的端口改为 8002。

## 第三方组件

地图工具使用高德地图开放平台提供的 AMap LBS Skill，按原有 MIT 许可分发。版权和许可见 [组件许可证](skills/amap-lbs-skill/LICENSE)。
