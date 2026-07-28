from typing import TypedDict, Optional
import json
from google.colab import userdata
from groq import Groq
from langgraph.graph import StateGraph, END

client = Groq(api_key=userdata.get('GROQ_API_KEY'))


class ComplaintState(TypedDict):
    complaint_text: str
    product_name: Optional[str]
    batch_number: Optional[str]
    facility_site: Optional[str]
    defect_description: Optional[str]
    severity: Optional[str]
    suggested_action: Optional[str]


def extract_fields(state: ComplaintState) -> dict:
    prompt = f"""Extract the following fields from this pharmaceutical complaint as valid JSON only, no other text:
- product_name
- batch_number
- facility_site
- defect_description

Complaint text:
{state['complaint_text']}
"""
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"}
    )
    raw_content = response.choices[0].message.content
    print("RAW EXTRACT OUTPUT:", repr(raw_content))
    result = json.loads(raw_content)
    return result


def assess_risk(state: ComplaintState) -> dict:
    prompt = f"""Based on this pharmaceutical complaint data, provide a risk assessment as valid JSON only, no other text, with exactly these two fields:
- severity (one of: "Minor", "Major", "Critical")
- suggested_action (a short, concrete next step)

Complaint data:
Product: {state['product_name']}
Batch: {state['batch_number']}
Facility: {state['facility_site']}
Defect: {state['defect_description']}
"""
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"}
    )
    raw_content = response.choices[0].message.content
    print("RAW ASSESS OUTPUT:", repr(raw_content))
    result = json.loads(raw_content)
    return result


graph = StateGraph(ComplaintState)
graph.add_node("extract", extract_fields)
graph.add_node("assess", assess_risk)
graph.set_entry_point("extract")
graph.add_edge("extract", "assess")
graph.add_edge("assess", END)

app = graph.compile()


def edit_complaint(current_data: dict, correction_text: str) -> dict:
    prompt = f"""Example:
Original data: {{"product_name": "Ibuprofen 200mg", "batch_number": "IB1000", "facility_site": "Chennai Plant", "defect_description": "Leaking blister"}}
Correction: "batch number should be IB2000 instead"
Correct output: {{"product_name": "Ibuprofen 200mg", "batch_number": "IB2000", "facility_site": "Chennai Plant", "defect_description": "Leaking blister"}}

Now do the same for this case.

Original data: {{"product_name": "{current_data.get('product_name')}", "batch_number": "{current_data.get('batch_number')}", "facility_site": "{current_data.get('facility_site')}", "defect_description": "{current_data.get('defect_description')}"}}
Correction: "{correction_text}"

Output ONLY the corrected JSON object, no other text, same 4 keys as the example.
"""
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"}
    )
    raw_content = response.choices[0].message.content
    print("RAW EDIT OUTPUT:", repr(raw_content))
    updated_fields = json.loads(raw_content)

    risk_state = {
        "complaint_text": current_data.get("complaint_text", ""),
        **updated_fields
    }
    risk_result = assess_risk(risk_state)

    return {**updated_fields, **risk_result}


complaint_text = """
From: quality@pharmadist.com
Subject: Complaint - Batch B4521

We received a shipment of Amoxicillin 500mg capsules, batch B4521,
manufactured at your Hyderabad API facility. Upon inspection,
approximately 15% of capsules in the affected cartons showed
visible discoloration and a foul odor. This appears to be a
quality defect in the finished dosage form (FDF). Please investigate
urgently as this stock was intended for hospital distribution.
"""
result = app.invoke({"complaint_text": complaint_text})
print(json.dumps(result, indent=2))