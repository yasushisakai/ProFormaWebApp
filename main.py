from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from Proforma_WebApp_preapi import compute_developer_decision


app = FastAPI(title="Proforma API (Mathematical Developer)", version="2.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ProformaRequest(BaseModel):
    ranking_Housing_Micro: float = Field(5, ge=0)
    ranking_InBuilding_Grocery: float = Field(5, ge=0)
    ranking_InBuilding_CommunityCenter: float = Field(5, ge=0)
    ranking_OffSite_ParkPlaza: float = Field(5, ge=0)


@app.get("/health")
def health() -> dict:
    return {"ok": True, "engine": "mathematical-developer"}


@app.post("/proforma")
def proforma(req: ProformaRequest):
    decision = compute_developer_decision(
        ranking_Housing_Micro=req.ranking_Housing_Micro,
        ranking_InBuilding_Grocery=req.ranking_InBuilding_Grocery,
        ranking_InBuilding_CommunityCenter=req.ranking_InBuilding_CommunityCenter,
        ranking_OffSite_ParkPlaza=req.ranking_OffSite_ParkPlaza,
    )

    # Keep legacy response contract for UI compatibility.
    response = {
        "summary_table": decision["summary_table"],
        "program_table": decision["program_table"],
        "reason": decision.get("reason", ""),
    }

    # Safe additive fields (should not break existing consumers)
    response["selected_quantities"] = decision.get("selected_quantities", {})
    response["diagnostics"] = decision.get("diagnostics", {})

    return response
