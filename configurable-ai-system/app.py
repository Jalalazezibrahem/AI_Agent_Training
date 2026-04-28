from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from ai_engine import analyze_customer_message
from database import (
    init_db,
    create_company,
    get_companies,
    get_company,
    save_analysis,
    get_analyses
)

app = FastAPI()

init_db()

templates = Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def home(request: Request):
    companies = get_companies()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"companies": companies}
)
    


@app.post("/company/create")
def create_company_route(
    company_name: str = Form(...),
    industry: str = Form(...),
    business_goal: str = Form(...),
    products: str = Form(...)
):
    company_id = create_company(
        company_name,
        industry,
        business_goal,
        products
    )

    return RedirectResponse(
        url=f"/company/{company_id}",
        status_code=303
    )


@app.get("/company/{company_id}")
def company_dashboard(request: Request, company_id: int):
    company = get_company(company_id)

    if company is None:
        raise HTTPException(status_code=404, detail="Company not found")

    analyses = get_analyses(company_id)

    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={
            "company": company,
            "analyses": analyses
        }
    )

    


@app.post("/company/{company_id}/analyze")
def analyze_message(
    request: Request,
    company_id: int,
    message: str = Form(...)
):
    company = get_company(company_id)

    if company is None:
        raise HTTPException(status_code=404, detail="Company not found")

    company_config = {
        "company_name": company["company_name"],
        "industry": company["industry"],
        "business_goal": company["business_goal"],
        "products": company["products"],
    }

    result = analyze_customer_message(company_config, message)

    save_analysis(company_id, message, result)

    return RedirectResponse(
        url=f"/company/{company_id}",
        status_code=303
    )