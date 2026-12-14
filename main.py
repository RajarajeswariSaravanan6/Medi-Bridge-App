from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI(title="MediConnect API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

with open("remedies_data.json", "r") as f:
    REMEDIES = json.load(f)

DOCTORS = [
    {"id": 1, "name": "Dr. Priya Nair", "specialty": "General Physician", "clinic": "City Care Clinic", "distance_km": 1.2, "fee": 300, "home_delivery": True},
    {"id": 2, "name": "Dr. Arjun Kumar", "specialty": "Ayurveda & Naturopathy", "clinic": "GreenLife Wellness", "distance_km": 2.5, "fee": 400, "home_delivery": True},
    {"id": 3, "name": "Dr. Meera Devi", "specialty": "Pediatrician", "clinic": "Apollo Neighborhood Clinic", "distance_km": 3.0, "fee": 500, "home_delivery": False}
]

ORDERS = []

@app.get("/")
def home():
    return {"status": "MediConnect Backend Running"}

@app.get("/dictionary")
def search_dictionary(query: str = "", category: str = ""):
    results = REMEDIES
    if query:
        results = [r for r in results if query.lower() in r["name"].lower() or any(query.lower() in h.lower() for h in r["helps_with"])]
    if category:
        results = [r for r in results if r["category"].lower() == category.lower()]
    return results

@app.get("/doctors")
def match_doctors(specialty: str = "", max_fee: int = 2000, delivery_only: bool = False):
    results = [d for d in DOCTORS if d["fee"] <= max_fee]
    if specialty:
        results = [d for d in results if specialty.lower() in d["specialty"].lower()]
    if delivery_only:
        results = [d for d in results if d["home_delivery"]]
    return results

@app.post("/order-medicine")
async def create_medicine_order(
    patient_name: str = Form(...),
    clinic_name: str = Form(...),
    delivery_address: str = Form(...),
    notes: str = Form(""),
    prescription_image: UploadFile = File(...)
):
    order = {
        "order_id": len(ORDERS) + 1,
        "patient_name": patient_name,
        "clinic_name": clinic_name,
        "delivery_address": delivery_address,
        "notes": notes,
        "uploaded_file": prescription_image.filename,
        "status": "Pending Clinic Verification & Bill"
    }
    ORDERS.append(order)
    return {"message": "Prescription sent to clinic chat!", "order": order}
