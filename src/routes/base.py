from fastapi import APIRouter,FastAPI
from fastapi.responses import JSONResponse

base_roter = APIRouter()



@base_roter.get("/")
async def root():
    return JSONResponse(content={"message": "Hello World"})