"""
UC-0C app.py
Number That Looks Right.
"""
import argparse
import csv
import sys

def load_dataset(input_path):
    rows = []
    with open(input_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows

def compute_growth(rows, ward, category, growth_type):
    # Enforcement 1: Refuse silent aggregations
    if not ward or "any" in ward.lower() or "all" in ward.lower():
        print("REFUSAL: Cannot aggregate across wards unless explicitly instructed.")
        sys.exit(1)
    if not category or "any" in category.lower() or "all" in category.lower():
        print("REFUSAL: Cannot aggregate across categories unless explicitly instructed.")
        sys.exit(1)

    # Enforcement 4: Growth type not specified -> refuse
    if not growth_type:
        print("REFUSAL: Growth type not specified. Please specify --growth-type (e.g. MoM, YoY). Never guessing.")
        sys.exit(1)
    
    filtered = [r for r in rows if r['ward'] == ward and r['category'] == category]
    filtered.sort(key=lambda x: x['period'])
    
    output = []
    for i in range(len(filtered)):
        current = filtered[i]
        period = current['period']
        actual_spend_str = current['actual_spend'].strip()
        
        # Enforcement 2: Flag Nulls
        if not actual_spend_str:
            reason = current.get('notes', 'No reason provided')
            output.append({
                'Ward': ward,
                'Category': category,
                'Period': period,
                'Actual Spend': 'NULL',
                'Growth': f'FLAGGED NULL: {reason}',
                'Formula': 'N/A'
            })
            continue
            
        actual_spend = float(actual_spend_str)
        growth_val = "N/A"
        formula = "N/A"
        
        if growth_type.lower() == 'mom' and i > 0:
            prev_spend_str = filtered[i-1]['actual_spend'].strip()
            if prev_spend_str:
                prev_spend = float(prev_spend_str)
                if prev_spend != 0:
                    pct = ((actual_spend - prev_spend) / prev_spend) * 100
                    sign = "+" if pct > 0 else ""
                    growth_val = f"{sign}{pct:.1f}%"
                    if current.get('notes'):
                        growth_val += f" ({current['notes'].strip()})"
                    # Enforcement 3: Show Formula
                    formula = f"(({actual_spend} - {prev_spend}) / {prev_spend}) * 100"
        
        output.append({
            'Ward': ward,
            'Category': category,
            'Period': period,
            'Actual Spend': str(actual_spend),
            'Growth': growth_val,
            'Formula': formula
        })
        
    return output

def main():
    parser = argparse.ArgumentParser(description="UC-0C Financial Growth Calculator")
    parser.add_argument("--input", required=True)
    parser.add_argument("--ward", required=False, default=None)
    parser.add_argument("--category", required=False, default=None)
    parser.add_argument("--growth-type", required=False, default=None)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    
    rows = load_dataset(args.input)
    results = compute_growth(rows, args.ward, args.category, args.growth_type)
    
    with open(args.output, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['Ward', 'Category', 'Period', 'Actual Spend', 'Growth', 'Formula'])
        writer.writeheader()
        writer.writerows(results)
    print(f"Done. Output written to {args.output}")

if __name__ == "__main__":
    main()
