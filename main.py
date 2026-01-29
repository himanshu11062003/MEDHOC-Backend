from fastapi import FastAPI
from uuid import uuid4

app = FastAPI(title="OPD Token Allocation Engine")

PRIORITY = {
    "emergency": 1,
    "paid": 2,
    "followup": 3,
    "walkin": 4,
    "online": 5
}

doctors = {}

# ------------------ Create Doctor ------------------
@app.post("/api/doctors")
def create_doctor(name: str, slots: list[str]):
    doctor_id = str(uuid4())
    doctors[doctor_id] = {
        "name": name,
        "slots": {
            slot: {
                "max_capacity": 5,
                "tokens": []
            } for slot in slots
        }
    }
    return {"doctor_id": doctor_id}


# ------------------ Book Token ------------------
@app.post("/api/tokens")
def book_token(
    doctor_id: str,
    slot: str,
    patient_name: str,
    source: str
):
    token = {
        "id": str(uuid4()),
        "patient": patient_name,
        "source": source,
        "priority": PRIORITY[source],
        "status": "booked"
    }

    slot_data = doctors[doctor_id]["slots"][slot]

    # Slot has space
    if len(slot_data["tokens"]) < slot_data["max_capacity"]:
        slot_data["tokens"].append(token)
        return {"status": "booked", "token": token}

    # Slot full → check priority
    lowest = max(slot_data["tokens"], key=lambda x: x["priority"])

    if token["priority"] < lowest["priority"]:
        slot_data["tokens"].remove(lowest)
        slot_data["tokens"].append(token)
        return {
            "status": "reallocated",
            "removed_token": lowest,
            "new_token": token
        }

    return {"status": "slot full, try another slot"}


# ------------------ Cancel / No-show ------------------
@app.post("/api/cancel")
def cancel_token(doctor_id: str, slot: str, token_id: str):
    slot_data = doctors[doctor_id]["slots"][slot]
    slot_data["tokens"] = [
        t for t in slot_data["tokens"] if t["id"] != token_id
    ]
    return {"status": "cancelled"}


# ------------------ View Schedule ------------------
@app.get("/api/schedule")
def view_schedule():
    return doctors
