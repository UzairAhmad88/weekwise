"""Run the standalone Weekwise study planner."""
from flask import Flask
from study_planner import planner

app = Flask(__name__)
app.register_blueprint(planner, url_prefix="/study-planner")


@app.get("/")
def home():
    from study_planner import schedule
    return schedule()


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run()

