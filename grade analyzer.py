import os

INPUT_FILE = "grades.txt"
OUTPUT_FILE = "report.txt"

def calculate_median(values):
    sorted_v = sorted(values)
    n = len(sorted_v)
    if n == 0:
        return 0
    if n % 2 == 1:
        return sorted_v[n // 2]
    else:
        return (sorted_v[n // 2 - 1] + sorted_v[n // 2]) / 2

def analyze_grades():
    if not os.path.exists(INPUT_FILE):
        print(f"Error: {INPUT_FILE} not found.")
        return

    processed_data = []
    warnings = []

    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()

    for line in lines:
        if not line.strip():
            continue

        if ":" not in line:
            continue

        subject, numbers_str = line.split(":", 1)
        subject = subject.strip()
        
        raw_values = numbers_str.split(",")
        valid_values = []

        for val in raw_values:
            val = val.strip()
            if not val:
                continue
            try:
                valid_values.append(float(val))
            except ValueError:
                warnings.append(f"Warning: Skipped invalid value '{val}' in subject '{subject}'")

        if not valid_values:
            continue

        mean_val = sum(valid_values) / len(valid_values)
        median_val = calculate_median(valid_values)
        min_val = min(valid_values)
        max_val = max(valid_values)
        count_val = len(valid_values)

        processed_data.append({
            "subject": subject,
            "mean": mean_val,
            "median": median_val,
            "min": min_val,
            "max": max_val,
            "count": count_val
        })

    if not processed_data:
        print("No valid data found to analyze.")
        return

    best_subject = max(processed_data, key=lambda x: x["mean"])

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("GRADE ANALYSIS REPORT\n")
        f.write("=" * 30 + "\n\n")

        for data in processed_data:
            f.write(f"Subject: {data['subject']}\n")
            f.write(f"  - Mean:    {data['mean']:.2f}\n")
            f.write(f"  - Median:  {data['median']:.2f}\n")
            f.write(f"  - Min:     {data['min']}\n")
            f.write(f"  - Max:     {data['max']}\n")
            f.write(f"  - Count:   {data['count']}\n")
            f.write("-" * 20 + "\n")

        f.write("\n" + "=" * 30 + "\n")
        f.write(f"HIGHEST MEAN PERFORMANCE:\n")
        f.write(f"Subject: {best_subject['subject']} ({best_subject['mean']:.2f})\n")

    for w in warnings:
        print(w)

    print("\nSummary:")
    for data in processed_data:
        print(f"{data['subject']:<15} | Mean: {data['mean']:.2f} | Count: {data['count']}")
    
    print(f"\nFull report saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    analyze_grades()