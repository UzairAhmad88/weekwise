# Weekwise

[Open the live planner](https://uzairahmad88.github.io/weekwise/) · [View deployment runs](https://github.com/UzairAhmad88/weekwise/actions/workflows/pages.yml)

Weekwise is a Flask study planner. Add up to six subjects, assign one to ten sessions per subject, then choose a five-, six- or seven-day week and a 25-, 45- or 60-minute session length. Select **Build my week** for a balanced timetable. **Print plan** prints the last generated result. Choose Save as PDF in the print dialog to keep it. Reset example returns to the sample plan.

The scheduler takes the shortest available day, preferring a different subject on ties. It retains every requested session and balances the days to within one session. A submitted plan is calculated per request. There is no database or account.

## GitHub Pages

A push to `main` runs the Python tests and builds an example timetable from the Flask template. GitHub Actions uploads only the generated website and publishes it on GitHub Pages. Pull requests run the checks without publishing. Keep **Settings > Pages > Source** set to **GitHub Actions**.

The published site schedules sessions in JavaScript, so subject names stay in the browser. The Python server calculates schedules when you run Flask locally. Both versions share the HTML, CSS, form controls and print layout.

To test the static edition after installing dependencies, run `python build_pages.py` and `python -m http.server 8080 --bind 127.0.0.1 --directory _site`. Visit http://127.0.0.1:8080/.

## Start in Windows PowerShell

Open the extracted folder in Visual Studio Code. Open Terminal > New Terminal. With Python 3.11 installed, run the following from the folder containing app.py.

~~~powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt pytest
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe app.py
~~~

If you use uv on Windows, the first two commands can be replaced by the following.

~~~powershell
uv venv .venv --python 3.11
uv pip install --python .venv\Scripts\python.exe -r requirements.txt pytest
~~~

Open http://127.0.0.1:5000/study-planner and http://127.0.0.1:5000/health. Press Ctrl+C to stop. The example totals 9 sessions and 405 minutes. The development server listens only on the local computer.

## Source guide

- app.py creates the Flask app, mounts the planner and exposes the health check.
- study_planner/__init__.py validates inputs, distributes sessions and renders the result.
- study_planner/templates/weekwise.html is the complete HTML form and schedule.
- study_planner/static contains browser behavior and print and mobile styling.
- tests/test_planner.py checks totals, health, escaping and invalid requests.
- .github/workflows/azure-deploy.yml is the GitHub Actions workflow for a dedicated Azure Web App.
- requirements.txt and Procfile declare dependencies and the production server.

## Optional manual deployment to a dedicated Azure Web App

Use a Linux Python 3.11 App Service with build automation enabled. Set SCM_DO_BUILD_DURING_DEPLOYMENT to true in App Service environment variables. Flask exposes app:app. The explicit startup command is `gunicorn --bind=0.0.0.0 --timeout 600 app:app`.

Create a GitHub repository for this project. In Azure, use a dedicated user-assigned managed identity. Grant Website Contributor on the new Web App only and federate the identity to the repository's main branch. In GitHub, under Settings > Secrets and variables > Actions, set the repository variable AZURE_WEBAPP_NAME to the new Web App name. Put AZURE_CLIENT_ID, AZURE_TENANT_ID and AZURE_SUBSCRIPTION_ID in repository secrets. Keep actual credentials out of Git.

Open Actions > Test and deploy Weekwise to Azure > Run workflow, choose main and monitor both jobs. The Azure job is manual and requires the variable and identity described above. It is separate from automatic GitHub Pages publishing. Verify the Web App at its HTTPS address and check /health. Use a dedicated app so the release does not replace another website.

[Microsoft setup guide](https://learn.microsoft.com/en-us/azure/app-service/deploy-github-actions)
