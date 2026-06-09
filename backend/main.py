from fastapi import FastAPI
from graph.workflow import app as graph_app
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.post("/generate")
def generate(data: dict):
    result = graph_app.invoke({
        "prompt": data["prompt"]
    })

    return result