from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from data_service import load_scores, clean_scores, enrich_scores, filter_scores, summarize
from charts import distribution_png, classification_chart_html

ROOT = Path(__file__).resolve().parent
app = FastAPI(title="Student Score Dashboard")
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")
templates = Jinja2Templates(directory=ROOT / "templates")

def get_data():
    return enrich_scores(clean_scores(load_scores()))

@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request, class_name: str | None = None):
    data = filter_scores(get_data(), class_name)
    classes = sorted(get_data()["class_name"].dropna().unique().tolist())
    return templates.TemplateResponse(request=request, name="dashboard.html", context={
        "summary": summarize(data), "students": data.to_dict(orient="records"),
        "classes": classes, "selected_class": class_name,
        "classification_chart": classification_chart_html(data)
    })

@app.get("/api/summary")
def api_summary(class_name: str | None = None):
    return summarize(filter_scores(get_data(), class_name))

@app.get("/api/students")
def api_students(class_name: str | None = None):
    return filter_scores(get_data(), class_name).to_dict(orient="records")

@app.get("/charts/distribution.png")
def chart_distribution(class_name: str | None = None):
    data = filter_scores(get_data(), class_name)
    return StreamingResponse(distribution_png(data), media_type="image/png",
                             headers={"Cache-Control": "no-store"})
