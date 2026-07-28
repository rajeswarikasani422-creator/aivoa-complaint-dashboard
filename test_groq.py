import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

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

prompt = f"""Extract the following fields from this pharmaceutical complaint as valid JSON only, no other text:
- product_name
- batch_number
- facility_site
- defect_description

Complaint text:
{complaint_text}
"""

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[{"role": "user", "content": prompt}]
)

print(response.choices[0].message.content)