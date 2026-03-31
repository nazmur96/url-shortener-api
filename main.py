from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"project": "url-shortener-api is running"}

# Minimal URL Shortener logic
urls = {}
@app.post("/shorten")
def shorten(url: str):
    short = "s" + str(len(urls)+1)
    urls[short] = url
    return {"short": short}

@app.get("/r/{short}")
def redirect(short: str):
    return {"url": urls.get(short, "not found")}
