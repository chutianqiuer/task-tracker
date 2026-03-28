# 未来放通用依赖：当前用户、分页等
from fastapi import Query
# 示例
def common_parameters(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1)
):
    return {"skip": skip, "limit": limit}