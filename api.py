import fastapi
from __init__ import *

app = fastapi.FastAPI()

@app.get("/")
async def read_root():
    return fastapi.responses.HTMLResponse(open('main.html').read())

@app.get("/run")
async def read_root(cmd:str, power:int, time:float):
    try:
        getattr(cmds, cmd) (
            power = int(power), 
            time = float(time)
        )
    except Exception as e:
       pc.warn(e)