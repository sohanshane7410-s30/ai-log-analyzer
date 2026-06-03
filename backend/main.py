from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from backend.analyzer import analyze_log
from backend.database import init_db
import sqlite3

app = FastAPI(title="AI Support Incident Engine")

# Initialize database
init_db()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "service": "AI Support Incident Engine",
        "status": "running"
    }

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    content = await file.read()

    result = analyze_log(content.decode("utf-8"))

    conn = sqlite3.connect("incidents.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO incidents
        (severity, summary, root_cause)
        VALUES (?, ?, ?)
        """,
        (
            result["severity"],
            result["summary"],
            result["root_cause"]
        )
    )

    conn.commit()
    conn.close()

    return result

@app.get("/incidents")
def get_incidents():
    conn = sqlite3.connect("incidents.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, severity, summary, root_cause
        FROM incidents
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    conn.close()

    return {
        "total_incidents": len(rows),
        "incidents": [
            {
                "incident_id": row[0],
                "severity": row[1],
                "summary": row[2],
                "root_cause": row[3]
            }
            for row in rows
        ]
    }
@app.get("/dashboard")
def dashboard():
    conn = sqlite3.connect("incidents.db")
    cursor = conn.cursor()

    cursor.execute("SELECT severity FROM incidents")
    rows = cursor.fetchall()
    conn.close()

    sev1 = sum(1 for r in rows if r[0] == "SEV-1 (Critical)")
    sev2 = sum(1 for r in rows if r[0] == "SEV-2 (High)")
    sev3 = sum(1 for r in rows if r[0] == "SEV-3 (Low)")

    return {
        "total": len(rows),
        "sev1_critical": sev1,
        "sev2_high": sev2,
        "sev3_low": sev3
    }
    rows = cursor.fetchall()
    conn.close()

    return [
        {
            "incident_id": row[0],
            "severity": row[1],
            "summary": row[2],
            "root_cause": row[3]
        }
        for row in rows
    ]