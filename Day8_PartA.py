# ============================================================
# PART A: Student Admission Decision System
# ============================================================

print("=== University Admission System ===\n")

# --- Input Validation ---
while True:
    try:
        entrance_score = float(input("Entrance Score (0-100): "))
        if not (0 <= entrance_score <= 100):
            print("  Error: Must be between 0 and 100.")
            continue
        break
    except ValueError:
        print("  Error: Enter a valid number.")

while True:
    try:
        gpa = float(input("GPA (0-10): "))
        if not (0 <= gpa <= 10):
            print("  Error: Must be between 0 and 10.")
            continue
        break
    except ValueError:
        print("  Error: Enter a valid number.")

while True:
    has_recommendation = input("Recommendation Letter? (yes/no): ").strip().lower()
    if has_recommendation in ("yes", "no"):
        break
    print("  Error: Enter 'yes' or 'no'.")

while True:
    category = input("Category (general/obc/sc_st): ").strip().lower()
    if category in ("general", "obc", "sc_st"):
        break
    print("  Error: Enter 'general', 'obc', or 'sc_st'.")

while True:
    try:
        extracurricular_score = float(input("Extracurricular Score (0-10): "))
        if not (0 <= extracurricular_score <= 10):
            print("  Error: Must be between 0 and 10.")
            continue
        break
    except ValueError:
        print("  Error: Enter a valid number.")

# --- Merit Rule: Auto-Admit with Scholarship ---
if entrance_score >= 95:
    print("\n--- Result ---")
    print("ADMITTED (Scholarship)")
    print("Reason: Entrance score >= 95 — Auto-admit with scholarship.")
    exit()

# --- Bonus Calculation ---
bonus = 0
bonus_details = []

if has_recommendation == "yes":
    bonus += 5
    bonus_details.append("+5 (recommendation)")

if extracurricular_score > 8:
    bonus += 3
    bonus_details.append("+3 (extracurricular)")

effective_score = entrance_score + bonus

# --- Category Cutoffs ---
cutoffs = {"general": 75, "obc": 65, "sc_st": 55}
cutoff = cutoffs[category]

# --- Display Calculation ---
print(f"\nBonus Applied  : {' '.join(bonus_details) if bonus_details else 'None'}")
print(f"Effective Score: {effective_score}")

# --- Decision ---
print("\n--- Result ---")

if gpa < 7.0:
    print("REJECTED")
    print(f"Reason: GPA {gpa} is below minimum requirement of 7.0.")
elif effective_score < cutoff:
    deficit = cutoff - effective_score
    if deficit <= 5:
        print("WAITLISTED")
        print(f"Reason: Effective score {effective_score} is {deficit} point(s) below {category.upper()} cutoff ({cutoff}).")
    else:
        print("REJECTED")
        print(f"Reason: Effective score {effective_score} does not meet {category.upper()} cutoff of {cutoff}.")
else:
    print("ADMITTED (Regular)")
    print(f"Reason: Meets {category.upper()} cutoff ({effective_score} >= {cutoff}) and GPA requirement ({gpa} >= 7.0).")
