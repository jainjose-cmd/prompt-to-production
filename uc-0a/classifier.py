"""
UC-0A — Complaint Classifier
Build this using the RICE → agents.md → skills.md → CRAFT workflow.
"""
import argparse
import csv
import re

ALLOWED_CATEGORIES = {
    "Pothole", "Flooding", "Streetlight", "Waste", "Noise", 
    "Road Damage", "Heritage Damage", "Heat Hazard", "Drain Blockage", "Other"
}

SEVERITY_KEYWORDS = [
    "injury", "child", "school", "hospital", "ambulance", 
    "fire", "hazard", "fell", "collapse"
]

def classify_complaint(row: dict) -> dict:
    original_description = row.get("description", "")
    description = original_description.lower()
    
    # Priority & Severity matching
    is_urgent = any(word in description for word in SEVERITY_KEYWORDS)
    priority = "Urgent" if is_urgent else "Standard"
    
    # Extract Reason
    reason = "No description provided."
    if original_description:
        # Simple sentence splitter
        sentences = [s.strip() + "." for s in re.split(r'[.!?]\s+', original_description) if s.strip()]
        for sentence_orig in sentences:
            sentence = sentence_orig.lower()
            if is_urgent and any(word in sentence for word in SEVERITY_KEYWORDS):
                reason = sentence_orig
                break
        if reason == "No description provided." and sentences:
            reason = sentences[0]
            
    # Category Assignment
    category = "Other"
    flag = "NEEDS_REVIEW"
    
    if "pothole" in description:
        category = "Pothole"
        flag = ""
    elif "flood" in description or "waterlogging" in description or "drain" in description and "block" in description:
        if "drain" in description: category = "Drain Blockage"
        else: category = "Flooding"
        flag = ""
    elif "light" in description or "streetlight" in description:
        category = "Streetlight"
        flag = ""
    elif "waste" in description or "garbage" in description:
        category = "Waste"
        flag = ""
    elif "noise" in description or "music" in description:
        category = "Noise"
        flag = ""
    elif "road damage" in description or "crack" in description or "broken" in description or "manhole" in description:
        category = "Road Damage"
        flag = ""
    elif "heritage" in description:
        category = "Heritage Damage"
        flag = ""
    elif "heat" in description:
        category = "Heat Hazard"
        flag = ""
    elif "drain blocked" in description or "blocked drain" in description:
        category = "Drain Blockage"
        flag = ""
        
    return {
        "category": category,
        "priority": priority,
        "reason": reason,
        "flag": flag,
    }

def batch_classify(input_path: str, output_path: str):
    with open(input_path, 'r', encoding='utf-8') as infile:
        reader = csv.DictReader(infile)
        rows = list(reader)
        fieldnames = reader.fieldnames + ["category", "priority", "reason", "flag"]
        
    for row in rows:
        classification = classify_complaint(row)
        row.update(classification)
        
    with open(output_path, 'w', encoding='utf-8', newline='') as outfile:
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="UC-0A Complaint Classifier")
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    batch_classify(args.input, args.output)
    print(f"Done. Results written to {args.output}")
