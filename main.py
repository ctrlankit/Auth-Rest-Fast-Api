from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.core.database import engine, Base
from app.routers.user_auth_router import router as user_auth_router
from fastapi.middleware.cors import CORSMiddleware
import re
from dotenv import load_dotenv
from fastapi import APIRouter

load_dotenv()


app = FastAPI(title="Client Form API")
api_v1_router = APIRouter(prefix="/api/v1")


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"success": False, "message": exc.detail},
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc: RequestValidationError):
    message = "Validation errors:"
    for error in exc.errors():
        message += f"\nField: {error['loc']}, Error: {error['msg']}"
        return JSONResponse(
            status_code=400,
            content={"success": False, "message": message},
        )


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

api_v1_router.include_router(user_auth_router, prefix="/users", tags=["Users"])
app.include_router(api_v1_router)


@app.get("/")
def read_root():
    return {"Hello": "World"}
