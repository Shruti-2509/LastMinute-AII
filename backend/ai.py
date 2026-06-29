import os
import json
from datetime import datetime
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


# ---------------------------------
# Calculate urgency
# ---------------------------------
def get_urgency(deadline_str):

    if not deadline_str or deadline_str == "No deadline":
        return {
            "level": "Low",
            "hours_left": None
        }

    try:
        deadline = datetime.fromisoformat(deadline_str)
        now = datetime.now()

        hours_left = round(
            (deadline - now).total_seconds() / 3600,
            1
        )

        if hours_left <= 0:
            level = "Overdue"
        elif hours_left <= 6:
            level = "Critical"
        elif hours_left <= 24:
            level = "High"
        elif hours_left <= 72:
            level = "Medium"
        else:
            level = "Low"

        return {
            "level": level,
            "hours_left": hours_left
        }

    except Exception:
        return {
            "level": "Unknown",
            "hours_left": None
        }


# ---------------------------------
# Main AI Function
# ---------------------------------
def prioritize(tasks):

    lines = tasks.split("\n")

    formatted = []

    for line in lines:

        if line.strip() == "":
            continue

        if "- Deadline:" in line:

            task_name, deadline = line.split("- Deadline:")

            task_name = task_name.strip()
            deadline = deadline.strip()

            info = get_urgency(deadline)

            urgency = info["level"]

            if info["hours_left"] is None:
                hours = "N/A"
            else:
                hours = f"{info['hours_left']} hrs left"

            formatted.append(
                f"""
Task: {task_name}
Deadline: {deadline}
Urgency: {urgency}
Time Remaining: {hours}
"""
            )

        else:

            formatted.append(
                f"""
Task: {line}
Deadline: No deadline
Urgency: Low
"""
            )

    final_tasks = "\n".join(formatted)

    prompt = f"""
You are LastMinute AI.

Analyze these tasks:

{final_tasks}

Return ONLY valid JSON.

Example:

{{
  "highestPriority":"Submission",
  "executionOrder":[
    "Submission",
    "Project"
  ],
  "schedule":[
    "8:00 PM Finish Submission",
    "9:00 PM Submit Submission"
  ],
  "risk":"Missing deadline",
  "tip":"Start immediately",
  "startNow":"Submission"
}}

Rules:
- Return ONLY JSON.
- Do NOT use markdown.
- Do NOT use ```json.
- Do NOT explain anything.
"""

    try:

        response = model.generate_content(prompt)

        text = response.text.strip()

        print("\n========== GEMINI RESPONSE ==========")
        print(text)
        print("=====================================\n")

        # Remove markdown if Gemini returns it
        text = text.replace("```json", "")
        text = text.replace("```", "").strip()

        result = json.loads(text)

        print("\n========== PARSED JSON ==========")
        print(result)
        print("=================================\n")

        return result

    except Exception as e:

        print("\n========== GEMINI ERROR ==========")
        print(e)
        print("==================================\n")

        return {
            "highestPriority": "Unable to analyze",
            "executionOrder": [],
            "schedule": [],
            "risk": "",
            "tip": "",
            "startNow": ""
        }