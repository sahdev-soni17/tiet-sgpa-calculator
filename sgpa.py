print("=== TIET SGPA Calculator ===")

num_subjects = int(input("How many subjects do you have? "))
total_credits = 0.0
weighted_sum = 0.0

for i in range(1, num_subjects + 1):
    print(f"\nSubject {i}:")
    credits = float(input("  Enter credits (e.g., 4.0 or 3.5): "))
    grade_point = float(input("  Enter grade point (10 for A+/A, 9 for A-, 8 for B, etc.): "))
    
    total_credits += credits
    weighted_sum += credits * grade_point

if total_credits > 0:
    sgpa = weighted_sum / total_credits
    print(f"\nYour Estimated SGPA is: {sgpa:.2f}")
else:
    print("\nTotal credits cannot be zero.")
