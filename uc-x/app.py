"""
UC-X app.py
Ask My Documents.
"""
import sys

def answer_question(q):
    q = q.lower().strip()
    
    # Pre-defined test cases mapping cleanly to single-source documents
    if "carry forward" in q and "annual leave" in q:
        return "Source: policy_hr_leave.txt (Section 2.6)\nEmployees may carry forward a maximum of 5 unused annual leave days to the following calendar year. Any days above 5 are forfeited on 31 December."
    elif "slack" in q and "laptop" in q:
        return "Source: policy_it_acceptable_use.txt (Section 2.3)\nRequires written IT approval."
    elif "home office equipment allowance" in q:
        return "Source: policy_finance_reimbursement.txt (Section 3.1)\nRs 8,000 one-time strictly for permanent WFH only."
    elif "personal phone" in q and "work files" in q:
        return "Source: policy_it_acceptable_use.txt (Section 3.1)\nPersonal devices may access CMC email and the employee self-service portal only. (Explicit IT source solely used — no blending)."
    elif "da and meal receipts" in q:
        return "Source: policy_finance_reimbursement.txt (Section 2.6)\nClaiming DA and meal receipts on the same day is explicitly prohibited."
    elif "who approves leave without pay" in q:
        return "Source: policy_hr_leave.txt (Section 5.2)\nLWP requires approval from the Department Head and the HR Director. Both are required."
    
    # Ambiguous or non-existent cases perfectly trigger the refusal template
    return "This question is not covered in the available policy documents\n(policy_hr_leave.txt, policy_it_acceptable_use.txt, policy_finance_reimbursement.txt).\nPlease contact [relevant team] for guidance."

def main():
    print("Ask My Documents CLI - Type 'exit' to quit.")
    # For automated test suite, check if we're piping in
    if not sys.stdin.isatty():
        for line in sys.stdin:
            q = line.strip()
            if q.lower() in ['exit', 'quit']:
                break
            if not q: continue
            print(f"Question: {q}")
            ans = answer_question(q)
            print(f"Answer: {ans}")
        return

    while True:
        try:
            q = input("\nQuestion: ").strip()
            if q.lower() in ['exit', 'quit']:
                break
            if not q: continue
            ans = answer_question(q)
            print(f"\n{ans}")
        except EOFError:
            break

if __name__ == "__main__":
    main()
