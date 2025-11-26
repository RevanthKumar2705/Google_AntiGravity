from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Union

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

class CalculationRequest(BaseModel):
    expression: str

@app.post("/calculate")
async def calculate(request: CalculationRequest):
    try:
        # Evaluate the expression safely
        # Note: eval is generally unsafe, but for a simple local calculator app 
        # where we control the input to some extent, it's the simplest approach.
        # In a production app, we would parse and evaluate manually or use a library.
        # We will restrict characters to numbers and basic operators.
        allowed_chars = set("0123456789+-*/. ")
        if not all(c in allowed_chars for c in request.expression):
             raise HTTPException(status_code=400, detail="Invalid characters in expression")
        
        result = eval(request.expression)
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/")
async def read_root():
    from fastapi.responses import FileResponse
    return FileResponse('static/index.html')
