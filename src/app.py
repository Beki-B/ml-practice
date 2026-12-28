from fastapi import FastAPI
from pydantic import BaseModel,Field

from preprocess import normalize

app = FastAPI(title = "ML Practice API")

class NormalizeRequest(BaseModel):
    values: list[float] = Field(min_length = 1)

class NormalizeResponse(BaseModel):
    normalized: list[float]

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/normalize", response_model=NormalizeResponse)
def normalize_values(request: NormalizeRequest):
    return {"normalized": normalize(request.values)}