from fastapi import FastAPI
from fastapi import Request
import uvicorn

app = FastAPI(
    title="Shivam",
    description="Learning",
    version="1.2.1",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",

)

@app.get("/")
def read_root():
    """Root End point - Health Check"""
    # Fastapi Converts this dict into json
    return{"message":"Welcome", "status":"Healthy"}



@app.get("/about")
def about_root():
    return {
        "message":"Welcome to about", "status":"healthy"
    }


@app.get("/orders")
def list_orders():
    return{
        "orders":[
            {"id" : 1, "item": "Butter Chicken1", "status": "delivered"},
            {"id" : 2, "item": "Butter Chicken2", "status": "preparing"},
            {"id" : 3, "item": "Butter Chicken3", "status": "delivered"},
        ]
    }

@app.get("/orders/status")
def order_status():
    return {
        "total_today": 2_30_40,
        "top_city": "Bengaluru"
    }



@app.get("/debug/request")
async def debug_root(request: Request):
    return {
        "method":request.method,
        "url": str(request.url),
        "headers":dict(request.headers),
        "path_params": request.path_params,
        "quesry_params": dict(request.query_params)
    }


    @app.get(
        "/orders/active",
        summary="Get Active Orders",
        description=(
            "Returns all the list"
        ),
        tags=["orders"],
    )
    def order_status():
        return{
            "active_orders":[
                {"id":1, }
            ]
        }