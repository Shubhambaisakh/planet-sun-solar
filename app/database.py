import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional

DB_PATH = Path(__file__).resolve().parent.parent / "planetsun.db"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = get_connection()
    cur = conn.cursor()

    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS site_settings (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS services (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            number_badge TEXT NOT NULL,
            slug TEXT UNIQUE NOT NULL,
            title TEXT NOT NULL,
            short_desc TEXT NOT NULL,
            full_content TEXT NOT NULL,
            benefits TEXT NOT NULL,
            image_url TEXT NOT NULL,
            sort_order INTEGER DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS blogs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            slug TEXT UNIQUE NOT NULL,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            author TEXT NOT NULL,
            published_date TEXT NOT NULL,
            excerpt TEXT NOT NULL,
            content TEXT NOT NULL,
            image_url TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS testimonials (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            city TEXT NOT NULL,
            quote TEXT NOT NULL,
            rating INTEGER DEFAULT 5
        );

        CREATE TABLE IF NOT EXISTS partners (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT NOT NULL,
            logo_text TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS stats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            label TEXT NOT NULL,
            value TEXT NOT NULL,
            icon TEXT NOT NULL,
            sort_order INTEGER DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source TEXT NOT NULL,
            name TEXT NOT NULL,
            email TEXT DEFAULT '',
            phone TEXT NOT NULL,
            city TEXT DEFAULT '',
            subject TEXT DEFAULT '',
            message TEXT DEFAULT '',
            extra_data TEXT DEFAULT '',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
    )

    # Seed site settings if empty
    cur.execute("SELECT COUNT(*) FROM site_settings")
    if cur.fetchone()[0] == 0:
        settings = [
            ("company_name", "Planet Sun India Private Limited"),
            ("brand_short", "Planet Sun India"),
            ("tagline", "Switch to Solar, Save the Planet"),
            ("hero_badge", "Switch to Solar, Save More!"),
            ("hero_title", "#No.1 Solar Distribution & Installation Company"),
            ("hero_subtitle", "Empowering homes, farms, and industries across India with high-efficiency solar energy systems, government-approved subsidies, and 24/7 engineering support."),
            ("email", "md@planetsunindia.com"),
            ("phone_1", "+91 91094 44443"),
            ("phone_2", "+91 97111 10458"),
            ("whatsapp_number", "919109444443"),
            ("address", "Godown No. 02, Survey No. 248, 256 and 257, Pawan Nagar, Musakheri, Indore, MP, 452001"),
            ("office_hours", "Mon - Sat (10.00AM - 06.30PM)"),
            ("years_experience", "08+"),
        ]
        cur.executemany("INSERT INTO site_settings (key, value) VALUES (?, ?)", settings)

    # Seed services
    cur.execute("SELECT COUNT(*) FROM services")
    if cur.fetchone()[0] == 0:
        services = [
            (
                "01",
                "products-distribution",
                "Products Distribution",
                "Authorized B2B & B2C distribution of Tier-1 solar panels, inverters, batteries, and BOS components across India.",
                "Planet Sun India is a leading authorized distributor for India's top Tier-1 solar manufacturers. We supply high-efficiency Mono-PERC, TOPCon, and Bifacial solar modules, string & hybrid inverters, and complete Balance of System (BOS) kits with pan-India logistics support.",
                "Tier-1 MNRE & ALMM approved modules|Competitive B2B dealer pricing|Pan-India warehouse & fast dispatch|Manufacturer warranty & technical backing",
                "https://images.unsplash.com/photo-1509391366360-2e959784a276?auto=format&fit=crop&w=900&q=80",
                1,
            ),
            (
                "02",
                "pm-surya-ghar-yojana",
                "PM Surya Ghar Yojana",
                "Get up to ₹78,000 central government subsidy on residential rooftop solar installations with hassle-free net metering.",
                "Under the PM Surya Ghar: Muft Bijli Yojana, residential homeowners can generate their own clean electricity and receive direct bank transfer (DBT) subsidies up to ₹78,000. We handle everything from portal registration and DISCOM approvals to installation and net-metering.",
                "Up to ₹78,000 direct bank subsidy|Up to 300 units free electricity/month|End-to-end DISCOM & portal documentation|25-year panel performance warranty",
                "https://images.unsplash.com/photo-1558449028-b53a39d100fc?auto=format&fit=crop&w=900&q=80",
                2,
            ),
            (
                "03",
                "pm-kusum-yojana",
                "PM Kusum Yojana",
                "Solar water pumping systems and grid-connected agricultural solar plants empowering farmers with reliable daytime power.",
                "PM-KUSUM (Pradhan Mantri Kisan Urja Suraksha evam Utthaan Mahabhiyan) enables farmers to install solar agricultural pumps (3 HP to 10 HP) and decentralized solar power plants on barren/agricultural land, reducing diesel dependency and creating additional income.",
                "60%+ government subsidy on solar pumps|Zero diesel cost & daytime irrigation|AC & DC submersible/surface pump options|5-year comprehensive AMC support",
                "https://images.unsplash.com/photo-1508514177221-188b1cf16e9d?auto=format&fit=crop&w=900&q=80",
                3,
            ),
            (
                "04",
                "commercial-solar",
                "Commercial Solar",
                "Custom rooftop and carport solar solutions for hotels, hospitals, schools, malls, and offices with rapid 3-4 year ROI.",
                "Commercial establishments face high daytime tariffs. Our commercial solar EPC solutions (10 kW to 500 kW) slash electricity bills by up to 80%, offer 40% accelerated depreciation tax benefits, and deliver an IRR exceeding 25%.",
                "40% Accelerated Depreciation tax benefit|3 to 4 years typical payback period|Zero-export & net-metering configurations|Real-time SCADA/app monitoring",
                "https://images.unsplash.com/photo-1497440001374-f26997328c1b?auto=format&fit=crop&w=900&q=80",
                4,
            ),
            (
                "05",
                "industrial-solar",
                "Industrial Solar",
                "Megawatt-scale captive, rooftop, and ground-mounted solar power plants engineered for factories and manufacturing units.",
                "We design and commission high-yield industrial solar plants (500 kW to 10+ MW) for textile, cold-storage, pharmaceutical, and heavy manufacturing facilities. Engineered for maximum structural safety, HT/LT synchronization, and uninterrupted industrial operations.",
                "MW-scale EPC & HT/LT grid synchronization|Significant reduction in per-unit power cost|High-wind-load & corrosion-resistant structures|Dedicated O&M and performance guarantees",
                "https://images.unsplash.com/photo-1466611653911-95081537e5b7?auto=format&fit=crop&w=900&q=80",
                5,
            ),
        ]
        cur.executemany(
            """INSERT INTO services
               (number_badge, slug, title, short_desc, full_content, benefits, image_url, sort_order)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            services,
        )

    # Seed stats
    cur.execute("SELECT COUNT(*) FROM stats")
    if cur.fetchone()[0] == 0:
        stats = [
            ("Projects Done", "10k+", "check-circle", 1),
            ("Happy Clients", "3K+", "users", 2),
            ("Experts Staff", "50+", "award", 3),
            ("Win Awards", "20+", "trophy", 4),
        ]
        cur.executemany(
            "INSERT INTO stats (label, value, icon, sort_order) VALUES (?, ?, ?, ?)",
            stats,
        )

    # Seed partners
    cur.execute("SELECT COUNT(*) FROM partners")
    if cur.fetchone()[0] == 0:
        partners = [
            ("Vikram Solar", "Solar Panels", "India's leading Tier-1 module manufacturer known for high-efficiency Mono-PERC and TOPCon panels.", "VIKRAM SOLAR"),
            ("Saatvik Solar", "Solar Panels", "Precision-engineered PV modules built for extreme Indian weather conditions.", "SAATVIK"),
            ("Waaree Energies", "Solar Panels", "India's largest solar panel manufacturer with global quality certifications.", "WAAREE"),
            ("Adani Solar", "Solar Panels", "Vertically integrated solar cell and module manufacturer delivering superior yield.", "ADANI SOLAR"),
            ("Sungrow", "Solar Inverters", "Global #1 inverter brand offering smart string and hybrid inverters with 98.6% efficiency.", "SUNGROW"),
            ("Polycab", "Cables & Inverters", "High-grade DC/AC solar cables and reliable grid-tie inverters.", "POLYCAB"),
            ("Havells", "Electrical & Solar", "Trusted Indian brand for solar inverters, DCDB/ACDB protection, and switchgear.", "HAVELLS"),
        ]
        cur.executemany(
            "INSERT INTO partners (name, category, description, logo_text) VALUES (?, ?, ?, ?)",
            partners,
        )

    # Seed testimonials
    cur.execute("SELECT COUNT(*) FROM testimonials")
    if cur.fetchone()[0] == 0:
        testimonials = [
            (
                "Anita Sharma",
                "Hotel Manager",
                "Bhopal",
                "Installing a 25 kW commercial solar plant with Planet Sun India cut our hotel's monthly electricity bill by 75%. Their team handled every DISCOM approval seamlessly.",
                5,
            ),
            (
                "Mukesh Patel",
                "Farmer",
                "Ujjain",
                "Under PM Kusum Yojana, Planet Sun India installed our 7.5 HP solar water pump in just 10 days. No more diesel expenses or waiting for night-time grid power.",
                5,
            ),
            (
                "Rajesh Verma",
                "Factory Owner",
                "Indore",
                "Their engineering quality and post-installation monitoring for our 150 kW industrial rooftop plant are unmatched. Truly a reliable EPC partner.",
                5,
            ),
            (
                "Vikram Joshi",
                "Homeowner",
                "Indore",
                "Our 5 kW rooftop system under PM Surya Ghar Yojana was commissioned on time, and the ₹78,000 subsidy arrived directly in our bank account.",
                5,
            ),
            (
                "Suresh Tiwari",
                "Cold Storage Owner",
                "Jabalpur",
                "Planet Sun India's 80 kW solar plant drastically reduced our daytime power expenses. Their team's technical support is always prompt.",
                5,
            ),
            (
                "Meena Deshmukh",
                "School Principal",
                "Bhopal",
                "Clean installation, transparent pricing, and zero hassle with DISCOM net-metering. Our campus now runs on clean solar energy.",
                5,
            ),
            (
                "Deepak Agrawal",
                "Dairy Farm Owner",
                "Dewas",
                "Switching our chilling unit to a 30 kW solar system cut our diesel generator dependency by more than 80%.",
                5,
            ),
            (
                "Kavita Raghuvanshi",
                "Hospital Administrator",
                "Gwalior",
                "Reliable daytime power is critical for our clinic. Their hybrid solar setup works seamlessly during grid fluctuations.",
                5,
            ),
            (
                "Harishankar Patidar",
                "Authorized Dealer",
                "Ratlam",
                "As a B2B partner, their Tier-1 panel stock availability and fast dispatch from the Indore warehouse keep our projects on schedule.",
                5,
            ),
        ]
        cur.executemany(
            "INSERT INTO testimonials (name, role, city, quote, rating) VALUES (?, ?, ?, ?, ?)",
            testimonials,
        )

    # Seed blogs
    cur.execute("SELECT COUNT(*) FROM blogs")
    if cur.fetchone()[0] == 0:
        blogs = [
            (
                "pm-surya-ghar-yojana-complete-guide-2026",
                "PM Surya Ghar Yojana: How to Claim Up to ₹78,000 Solar Subsidy",
                "Government Schemes",
                "Planet Sun India Private Limited",
                "19 Feb",
                "A step-by-step guide to eligibility, subsidy slabs, and online registration for residential rooftop solar in India.",
                "The PM Surya Ghar: Muft Bijli Yojana is transforming residential energy across India. Homeowners installing 1 kW to 3 kW+ rooftop solar systems can receive up to ₹78,000 directly in their bank account.\n\n### Subsidy Structure\n- **Up to 2 kW:** ₹30,000 per kW\n- **Additional capacity up to 3 kW:** ₹18,000 per kW\n- **3 kW and above:** Capped at ₹78,000\n\n### How Planet Sun India Helps\nFrom site survey and technical feasibility to net-metering and subsidy disbursement tracking, our team manages the entire lifecycle.",
                "https://images.unsplash.com/photo-1509391366360-2e959784a276?auto=format&fit=crop&w=800&q=80",
            ),
            (
                "commercial-solar-roi-and-tax-benefits",
                "Why Commercial & Industrial Businesses Are Switching to Solar in 2026",
                "Commercial Solar",
                "Planet Sun India Private Limited",
                "01 Mar",
                "Discover how accelerated depreciation and falling panel costs deliver a 3-year payback for Indian businesses.",
                "With commercial electricity tariffs rising steadily, solar energy is no longer just a green choice—it is a high-return financial investment.\n\n### Key Financial Advantages\n1. **40% Accelerated Depreciation:** Significantly lowers corporate tax liability in Year 1.\n2. **3–4 Year Payback:** Enjoy 20+ years of virtually free daytime power after payback.\n3. **ESG Compliance:** Boost your brand's sustainability credentials.",
                "https://images.unsplash.com/photo-1497440001374-f26997328c1b?auto=format&fit=crop&w=800&q=80",
            ),
            (
                "pm-kusum-yojana-solar-pumps-for-farmers",
                "PM Kusum Yojana: Empowering Indian Farmers with Solar Irrigation",
                "Agriculture",
                "Planet Sun India Private Limited",
                "03 Mar",
                "Learn how solar water pumps eliminate diesel costs and provide reliable daytime irrigation for farms.",
                "Agriculture depends on timely irrigation, yet erratic grid supply and expensive diesel generators eat into farmer profits. PM-KUSUM solves this with subsidized solar pumps.\n\n### Benefits for Farmers\n- **Daytime Irrigation:** Reliable water supply whenever the sun shines.\n- **Low Upfront Cost:** Up to 60% subsidy support.\n- **Zero Fuel Cost:** Save lakhs of rupees over the pump's 25-year lifespan.",
                "https://images.unsplash.com/photo-1508514177221-188b1cf16e9d?auto=format&fit=crop&w=800&q=80",
            ),
        ]
        cur.executemany(
            """INSERT INTO blogs
               (slug, title, category, author, published_date, excerpt, content, image_url)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            blogs,
        )

    conn.commit()
    conn.close()


def get_settings() -> Dict[str, str]:
    conn = get_connection()
    rows = conn.execute("SELECT key, value FROM site_settings").fetchall()
    conn.close()
    return {row["key"]: row["value"] for row in rows}


def get_services() -> List[Dict[str, Any]]:
    conn = get_connection()
    rows = conn.execute("SELECT * FROM services ORDER BY sort_order ASC, id ASC").fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_service_by_slug(slug: str) -> Optional[Dict[str, Any]]:
    conn = get_connection()
    row = conn.execute("SELECT * FROM services WHERE slug = ?", (slug,)).fetchone()
    conn.close()
    return dict(row) if row else None


def get_blogs(category: Optional[str] = None, query: Optional[str] = None) -> List[Dict[str, Any]]:
    conn = get_connection()
    sql = "SELECT * FROM blogs WHERE 1=1"
    params: List[Any] = []
    if category and category != "All":
        sql += " AND category = ?"
        params.append(category)
    if query:
        sql += " AND (title LIKE ? OR excerpt LIKE ? OR content LIKE ?)"
        like = f"%{query}%"
        params.extend([like, like, like])
    sql += " ORDER BY id DESC"
    rows = conn.execute(sql, params).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_blog_by_slug(slug: str) -> Optional[Dict[str, Any]]:
    conn = get_connection()
    row = conn.execute("SELECT * FROM blogs WHERE slug = ?", (slug,)).fetchone()
    conn.close()
    return dict(row) if row else None


def get_testimonials() -> List[Dict[str, Any]]:
    conn = get_connection()
    rows = conn.execute("SELECT * FROM testimonials ORDER BY id DESC").fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_partners() -> List[Dict[str, Any]]:
    conn = get_connection()
    rows = conn.execute("SELECT * FROM partners ORDER BY id ASC").fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_stats() -> List[Dict[str, Any]]:
    conn = get_connection()
    rows = conn.execute("SELECT * FROM stats ORDER BY sort_order ASC, id ASC").fetchall()
    conn.close()
    return [dict(r) for r in rows]
