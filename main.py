from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def root(): return {"msg": "星座运势API"}
@app.get("/today")
def today(sign: str = "白羊座"):
    return {"success": True, "luck": 85}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
