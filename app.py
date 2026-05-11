from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from datetime import datetime
import httpx
import os
import json

app = FastAPI()

# Mock data
PROMPTS = [
    {"id": 1, "prompt": "Optimize customer query handling.", "created_at": datetime.now()},
    {"id": 2, "prompt": "Generate email marketing script.", "created_at": datetime.now()},
]

class Prompt(BaseModel):
    prompt: str

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.get("/prompts", response_model=List[Prompt])
async def get_prompts():
    return PROMPTS

@app.post("/prompts", response_model=Prompt)
async def create_prompt(prompt: Prompt):
    new_prompt = {"id": len(PROMPTS) + 1, "prompt": prompt.prompt, "created_at": datetime.now()}
    PROMPTS.append(new_prompt)
    return new_prompt

@app.get("/prompts/{prompt_id}", response_model=Prompt)
async def get_prompt(prompt_id: int):
    prompt = next((p for p in PROMPTS if p["id"] == prompt_id), None)
    if prompt is None:
        raise HTTPException(status_code=404, detail="Prompt not found")
    return prompt

@app.post("/optimize", response_model=Prompt)
async def optimize_prompt(prompt: Prompt):
    # Simulate an external API call for prompt optimization (mock)
    async with httpx.AsyncClient() as client:
        response = await client.get("https://api.mockoptimization.com/optimize", params={"prompt": prompt.prompt})
        optimized_prompt = prompt.prompt + " (optimized)"
    return {"id": len(PROMPTS) + 1, "prompt": optimized_prompt, "created_at": datetime.now()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)