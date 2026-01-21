from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates


app = FastAPI()

templates = Jinja2Templates(directory="templates")

posts:list[dict] = [
    {
        "id":1,
        "author":"Corey Schafer",
        "title":"FastAPI is awesome",
        "content":"This frameworks is really easy to use and super fast.",
        "date_posted":"April 20, 2025"
    },{

    
    "id": 2,
    "author": "Sebastián Ramírez",
    "title": "Why FastAPI Scales Well",
    "content": "FastAPI provides high performance, automatic validation, and great developer experience out of the box.",
    "date_posted": "May 5, 2025"
}]


@app.get("/",response_class=HTMLResponse)
def home(request:Request):
    return templates.TemplateResponse(request, "home.html",{"posts":posts, "title":"Shubham"})


@app.get("/api/posts")
def get_posts():
    return {"data":posts}