from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.database import (
    get_blog_by_slug,
    get_blogs,
    get_connection,
    get_partners,
    get_service_by_slug,
    get_services,
    get_settings,
    get_stats,
    get_testimonials,
    init_db,
)

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="Planet Sun India - Dynamic Solar Platform")
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


@app.on_event("startup")
def on_startup() -> None:
    init_db()


def common_context(request: Request) -> dict:
    return {
        "request": request,
        "settings": get_settings(),
        "services": get_services(),
    }


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    ctx = common_context(request)
    ctx.update(
        {
            "stats": get_stats(),
            "partners": get_partners(),
            "testimonials": get_testimonials(),
            "blogs": get_blogs()[:3],
        }
    )
    return templates.TemplateResponse(request, "index.html", ctx)


@app.get("/about/", response_class=HTMLResponse)
def about(request: Request):
    ctx = common_context(request)
    ctx.update({"stats": get_stats(), "partners": get_partners()})
    return templates.TemplateResponse(request, "about.html", ctx)


@app.get("/service/{slug}/", response_class=HTMLResponse)
def service_detail(request: Request, slug: str):
    service = get_service_by_slug(slug)
    if not service:
        raise HTTPException(status_code=404, detail="Service not found")
    ctx = common_context(request)
    benefits_list = [b.strip() for b in service["benefits"].split("|") if b.strip()]
    ctx.update({"service": service, "benefits_list": benefits_list})
    return templates.TemplateResponse(request, "service_detail.html", ctx)


@app.get("/solar-calculator/", response_class=HTMLResponse)
def solar_calculator(request: Request):
    return templates.TemplateResponse(request, "solar_calculator.html", common_context(request))


@app.get("/solar-subsidy/", response_class=HTMLResponse)
def solar_subsidy(request: Request):
    return templates.TemplateResponse(request, "solar_subsidy.html", common_context(request))


@app.get("/dealership/", response_class=HTMLResponse)
def dealership(request: Request):
    ctx = common_context(request)
    ctx.update({"partners": get_partners()})
    return templates.TemplateResponse(request, "dealership.html", ctx)


@app.get("/blogs/", response_class=HTMLResponse)
def blogs(request: Request, category: Optional[str] = None, q: Optional[str] = None):
    ctx = common_context(request)
    all_blogs = get_blogs()
    categories = ["All"] + sorted({b["category"] for b in all_blogs})
    filtered = get_blogs(category=category, query=q)
    ctx.update(
        {
            "blogs": filtered,
            "categories": categories,
            "active_category": category or "All",
            "search_query": q or "",
        }
    )
    return templates.TemplateResponse(request, "blogs.html", ctx)


@app.get("/post/{slug}/", response_class=HTMLResponse)
def blog_detail(request: Request, slug: str):
    post = get_blog_by_slug(slug)
    if not post:
        raise HTTPException(status_code=404, detail="Article not found")
    ctx = common_context(request)
    recent_posts = [b for b in get_blogs() if b["slug"] != slug][:4]
    ctx.update({"post": post, "recent_posts": recent_posts})
    return templates.TemplateResponse(request, "blog_detail.html", ctx)


@app.get("/contact/", response_class=HTMLResponse)
def contact(request: Request):
    return templates.TemplateResponse(request, "contact.html", common_context(request))


@app.get("/careers/", response_class=HTMLResponse)
def careers(request: Request):
    return templates.TemplateResponse(request, "careers.html", common_context(request))


@app.get("/investor-relations/", response_class=HTMLResponse)
def investor_relations(request: Request):
    return templates.TemplateResponse(request, "investor_relations.html", common_context(request))


@app.get("/privacy-policy/", response_class=HTMLResponse)
def privacy_policy(request: Request):
    return templates.TemplateResponse(request, "privacy_policy.html", common_context(request))


@app.get("/terms-conditions/", response_class=HTMLResponse)
def terms_conditions(request: Request):
    return templates.TemplateResponse(request, "terms_conditions.html", common_context(request))


# ---------------- API ENDPOINTS ---------------- #


@app.post("/api/leads")
def submit_lead(
    source: str = Form(...),
    name: str = Form(...),
    phone: str = Form(...),
    email: str = Form(""),
    city: str = Form(""),
    subject: str = Form(""),
    message: str = Form(""),
    extra_data: str = Form(""),
):
    conn = get_connection()
    conn.execute(
        """INSERT INTO leads (source, name, email, phone, city, subject, message, extra_data)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
        (source, name.strip(), email.strip(), phone.strip(), city.strip(), subject.strip(), message.strip(), extra_data),
    )
    conn.commit()
    conn.close()
    return JSONResponse(
        {"status": "success", "message": "Thank you! Our solar expert will contact you shortly."}
    )


@app.post("/api/calculate-solar")
def calculate_solar(
    name: str = Form(...),
    phone: str = Form(...),
    monthly_bill: float = Form(...),
    monthly_units: float = Form(...),
):
    # Standard Indian solar sizing: ~120 units/month per 1 kW
    kw_required = max(1.0, round(monthly_units / 120.0, 1))
    panels_needed = max(2, int(round((kw_required * 1000) / 550)))  # 550W Mono-PERC/TOPCon panels
    annual_generation = int(round(kw_required * 1440))  # ~1440 kWh/kW/year
    co2_offset_tons = round(annual_generation * 0.00082, 1)

    # PM Surya Ghar Yojana subsidy calculation
    if kw_required <= 2:
        subsidy = int(round(kw_required * 30000))
    elif kw_required < 3:
        subsidy = int(60000 + round((kw_required - 2) * 18000))
    else:
        subsidy = 78000

    result = {
        "kw_required": kw_required,
        "panels_needed": panels_needed,
        "annual_generation": annual_generation,
        "co2_offset_tons": co2_offset_tons,
        "subsidy": subsidy,
        "estimated_annual_savings": int(round(monthly_bill * 12 * 0.85)),
    }

    conn = get_connection()
    conn.execute(
        """INSERT INTO leads (source, name, phone, extra_data)
           VALUES (?, ?, ?, ?)""",
        (
            "Solar Calculator",
            name.strip(),
            phone.strip(),
            json.dumps({"monthly_bill": monthly_bill, "monthly_units": monthly_units, **result}),
        ),
    )
    conn.commit()
    conn.close()

    return JSONResponse({"status": "success", "result": result})

