from flask import Flask

app = Flask(__name__)


@app.get("/")
def index():
    return "<h1>cloudploy-matrix-python</h1>"


@app.get("/health")
def health():
    return "ok"
