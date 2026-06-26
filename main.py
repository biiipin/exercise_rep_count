from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import subprocess
import sys
import os

from leaderboard import LeaderboardManager


app = FastAPI()


# ================= STATIC =================

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)


# ================= TEMPLATE =================

templates = Jinja2Templates(
    directory="templates"
)


# ================= LEADERBOARD =================

lb = LeaderboardManager(
    "data/leaderboard.json"
)


# ================= EXERCISES =================

EXERCISE_SCRIPTS = {
    "pushup": "exercises/pushup.py",
    "squat": "exercises/squat.py",
    "jumpingjack": "exercises/jumpingjack.py",
    "skipping": "exercises/skipping.py"
}


# ================= HOME =================

@app.get("/")
async def index(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "leaderboard": lb.get_all()
        }
    )


# ================= LAUNCH =================

@app.post("/api/launch")
async def launch(request: Request):

    try:
        data = await request.json()

    except:
        return JSONResponse(
            {
                "error": "Invalid JSON"
            },
            status_code=400
        )


    name = str(data.get("name", "")).strip()

    exercise = str(
        data.get("exercise", "")
    ).lower().strip()


    if not name:
        return JSONResponse(
            {
                "error": "Please enter name"
            },
            status_code=400
        )


    if exercise not in EXERCISE_SCRIPTS:
        return JSONResponse(
            {
                "error": "Invalid exercise"
            },
            status_code=400
        )


    script = EXERCISE_SCRIPTS[exercise]


    if not os.path.exists(script):
        return JSONResponse(
            {
                "error": f"{script} missing"
            },
            status_code=500
        )


    try:

        result = subprocess.run(
            [
                sys.executable,
                script
            ],
            capture_output=True,
            text=True,
            cwd=os.getcwd()
        )


        if result.returncode != 0:
            return JSONResponse(
                {
                    "error": result.stderr
                },
                status_code=500
            )


        score = 0


        for line in result.stdout.splitlines():

            if "Total" in line:

                try:
                    score = int(
                        line.split(":")[-1]
                    )

                except:
                    pass


        lb.add_score(
            exercise,
            name,
            score
        )


        return {
            "success": True,
            "score": score
        }


    except Exception as e:

        return JSONResponse(
            {
                "error": str(e)
            },
            status_code=500
        )


# ================= LEADERBOARD =================

@app.get("/api/leaderboard")
async def leaderboard():

    return lb.get_all()


# ================= HEALTH =================

@app.get("/health")
async def health():

    return {
        "status": "ok"
    }