from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional

app = FastAPI()

tickets_db = [
    {"id": 1, "movie_name": "Doctor Strange 3", "room_code": "IMAX-01", "quantity": 2, "status": "confirmed", "created_at": "2026-07-01T19:00:00Z"},
    {"id": 2, "movie_name": "Avatar 3", "room_code": "PREMIUM-02", "quantity": 1, "status": "confirmed", "created_at": "2026-07-01T20:15:00Z"}
]

class StandardResponse(BaseModel):
    statusCode: int
    message: str
    data: Optional[lambda: None] = None 
    error: Optional[str] = None
    timestamp: str = Field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    path: str

@app.get("/tickets", response_model=StandardResponse, status_code=status.HTTP_200_OK)
def get_all_tickets():
    return StandardResponse(
        statusCode=200,
        message="Lấy danh sách vé thành công!",
        data=tickets_db,
        path="/tickets"
    )

