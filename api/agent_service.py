from pathlib import Path

import uvicorn
from fastapi import FastAPI
from starlette.responses import FileResponse

from app import main

# 创建FastAPI实例
app = FastAPI()

# 创建调用后端主智能体的接口
@app.get("/api/query_agent/{query}")
async def query_agent(query: str):
    # return "测试成功"
    return await main(query)


# 创建一个获取首页页面的接口
@app.get("/index")
async def get_index():
    # 获取首页的路径
    travel_agent_path = Path(__file__).parents[1]
    # 设置首页的类路径
    index_path = travel_agent_path / "pages/index.html"
    return FileResponse(
        path=index_path,
        status_code=200,
        media_type="text/html"
    )

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1")