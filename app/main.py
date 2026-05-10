from fastapi import FastAPI,Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.websocket.chat import router as chat_router

app=FastAPI()
#static file 
app.mount("/static",StaticFiles(directory="app/static"),name="static")
#Templates
templates=Jinja2Templates(directory="app/templates")
#Include websocket router
app.include_router(chat_router)

@app.get("/")
async def home(request:Request):
    return templates.TemplateResponse(
        "index.html",
        {"request":request}
    )