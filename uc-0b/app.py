"""
UC-0B app.py
Build this using the RICE + agents.md + skills.md + CRAFT workflow.
"""
import argparse
import re

def retrieve_policy(input_path: str) -> dict:
    sections = {}
    with open(input_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Extract clauses formatted like "2.3 Employees must submit..."
    matches = re.findall(r'(\d\.\d)\s+(.*?)(?=\n\d\.\d|\n\n═|\Z)', content, re.DOTALL)
    for clause, text in matches:
        # Clean up line breaks for single-line readability
        sections[clause] = text.strip().replace('\n    ', ' ')
    return sections

def summarize_policy(sections: dict) -> str:
    # the 10 target clauses exactly as requested
    required_clauses = ['2.3', '2.4', '2.5', '2.6', '2.7', '3.2', '3.4', '5.2', '5.3', '7.2']
    summary = ["# HR Leave Policy Summary - Binding Clauses\n"]
    
    for clause in required_clauses:
        if clause in sections:
            text = sections[clause]
            # Verbatim quoting prevents condition dropping, softening, and scope bleed.
            summary.append(f"Clause {clause}:\n\"{text}\"")
    
    return "\n\n".join(summary)


def main():
    parser = argparse.ArgumentParser(description="UC-0B Summary Generator")
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    
    sections = retrieve_policy(args.input)
    summary_text = summarize_policy(sections)
    
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(summary_text)

    print(f"Done. Summary written to {args.output}")

if __name__ == "__main__":
    main()
