from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from fastapi.responses import RedirectResponse

app = FastAPI()

# Store latest angle in memory
current_angle: Optional[float] = 0


class AngleData(BaseModel):
    angle: float


@app.get("/", include_in_schema=False)
async def redirect_to_docs():
    return RedirectResponse(url="/redoc")

@app.post("/angle")
def update_angle(data: AngleData):
    global current_angle
    current_angle = data.angle
    return {"status": "ok", "angle": current_angle}


@app.get("/angle")
def get_angle():
    return {"angle": current_angle}

