"""Weekwise planner. A plan is computed per request, never stored on the server."""
from flask import Blueprint, make_response, render_template, request

planner = Blueprint("planner", __name__, template_folder="templates", static_folder="static")
DAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
EXAMPLE = (("Cloud Computing", 4), ("Data Structures", 3), ("Linear Algebra", 2))


def distribute(courses, days):
    """Give each topic distinct days where possible, preferring the shortest day."""
    week = [[] for _ in range(days)]
    cursor = 0
    for color, (name, count) in enumerate(courses):
        for _ in range(count):
            idx = min(range(days), key=lambda d: (
                len(week[d]), (color, name) in week[d], (d - cursor) % days
            ))
            week[idx].append((color, name))
            cursor = (idx + 1) % days
    return week


def read_plan(form):
    names, counts = form.getlist("subject"), form.getlist("sessions")
    if len(names) != len(counts) or not 1 <= len(names) <= 6:
        raise ValueError("Choose one to six subjects and give each a session count.")
    if form.get("days") not in ("5", "6", "7") or form.get("minutes") not in ("25", "45", "60"):
        raise ValueError("Choose a listed week length and session length.")
    courses = []
    seen = set()
    for raw, value in zip(names, counts):
        name = " ".join(raw.split())
        if not 1 <= len(name) <= 40:
            raise ValueError("Each subject needs a name of 1 to 40 characters.")
        if name.casefold() in seen:
            raise ValueError("Subject names must be different. Combine duplicate sessions.")
        if value not in {str(n) for n in range(1, 11)}:
            raise ValueError("Each subject needs 1 to 10 sessions.")
        seen.add(name.casefold())
        courses.append((name, int(value)))
    return courses, int(form["days"]), int(form["minutes"])


@planner.route("", methods=["GET", "POST"], strict_slashes=False)
def schedule(static_site=False):
    courses, days, minutes = EXAMPLE, 5, 45
    error = ""
    rows = courses
    if request.method == "POST":
        if request.content_length and request.content_length > 16384:
            return "Plan too large", 413
        try:
            courses, days, minutes = read_plan(request.form)
            rows = courses
        except ValueError as exc:
            error = str(exc)
            rows = list(zip(request.form.getlist("subject"), request.form.getlist("sessions")))[:6] or EXAMPLE
            if request.form.get("days") in ("5", "6", "7"):
                days = int(request.form["days"])
            if request.form.get("minutes") in ("25", "45", "60"):
                minutes = int(request.form["minutes"])
    week = distribute(courses, days) if not error else []
    total = sum(map(len, week))
    response = make_response(render_template(
        "weekwise.html", courses=rows, days=days, minutes=minutes,
        schedule=list(zip(DAYS, week)), error=error, total=total,
        hours=total * minutes // 60, remainder=total * minutes % 60,
        example=request.method == "GET", static_site=static_site
    ), 400 if error else 200)
    response.headers["Cache-Control"] = "no-store"
    return response
