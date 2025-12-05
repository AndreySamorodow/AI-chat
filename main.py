from contextlib import asynccontextmanager
from fastapi import Body, FastAPI, Request
from ai_client import get_answer_ai
from db import Base, engine, get_user_requests, add_request_data
from fastapi.middleware.cors import CORSMiddleware

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {"status": "ok", "message": "URL shortener API is running"}


@app.get("/AI")
async def get_my_requests(requests: Request):
    ip_address=requests.client.host
    user_requests = await get_user_requests(ip_address=ip_address)
    return user_requests


@app.post("/AI")
async def get_answer(
    requests: Request,
    prompt: str = Body(embed=True)
):
    ip_address=requests.client.host
    answer = await get_answer_ai(prompt)
    await add_request_data(ip_address, prompt, answer)

    return answer

