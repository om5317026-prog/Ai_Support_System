def tracking_tool(context: dict = {}) -> dict:
    return {
        "order_id": "ORD-98231",
        "status": "In Transit",
        "estimated_delivery": "2025-05-18",
        "carrier": "FedEx",
        "tracking_number": "FX928374651"
    }

def refund_tool(context: dict = {}) -> dict:
    return {
        "refund_id": "REF-44821",
        "status": "Approved",
        "amount": "$89.99",
        "method": "Original payment method",
        "processing_days": 3
    }

def complaint_tool(context: dict = {}) -> dict:
    return {
        "ticket_id": "TKT-77341",
        "status": "Logged",
        "priority": "Medium",
        "message": "Your complaint has been recorded and will be reviewed within 24 hours."
    }

def escalation_tool(context: dict = {}) -> dict:
    return {
        "ticket_id": "ESC-11092",
        "status": "Escalated",
        "assigned_to": "Senior Support Team",
        "expected_response": "Within 2 hours",
        "contact": "support@company.com"
    }

def hotel_tool(context: dict = {}) -> dict:
    hotels = [
        {"name": "Grand Palace Hotel",  "price": "$220", "rating": 4.8, "location": "Downtown Dubai"},
        {"name": "Desert Rose Resort",  "price": "$175", "rating": 4.5, "location": "Palm Jumeirah"},
        {"name": "City Comfort Inn",    "price": "$95",  "rating": 4.1, "location": "Deira"},
        {"name": "Luxury Sands Suites", "price": "$310", "rating": 4.9, "location": "Marina"},
        {"name": "Budget Bay Hotel",    "price": "$60",  "rating": 3.8, "location": "Al Barsha"},
    ]
    if context.get("filter") == "cheaper":
        hotels = [h for h in hotels if int(h["price"].replace("$", "")) < 150]
    return {"hotels": hotels}

def flight_tool(context: dict = {}) -> dict:
    return {
        "flights": [
            {"airline": "Emirates",       "from": "DXB", "to": "LHR", "price": "$520", "duration": "7h 20m", "departure": "08:00"},
            {"airline": "Flydubai",       "from": "DXB", "to": "LHR", "price": "$310", "duration": "8h 45m", "departure": "14:30"},
            {"airline": "British Airways","from": "DXB", "to": "LHR", "price": "$480", "duration": "7h 35m", "departure": "22:15"},
        ]
    }

TOOL_MAP = {
    "order_tracking": tracking_tool,
    "refund_request": refund_tool,
    "complaint":      complaint_tool,
    "escalation":     escalation_tool,
    "hotel_search":   hotel_tool,
    "flight_search":  flight_tool,
}

UI_TYPE_MAP = {
    "order_tracking": "tracking_page",
    "refund_request": "refund_page",
    "complaint":      "complaint_page",
    "escalation":     "escalation_page",
    "hotel_search":   "hotel_page",
    "flight_search":  "flight_page",
}