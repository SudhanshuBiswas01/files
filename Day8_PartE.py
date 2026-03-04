# ============================================================
# PART E: Smart Transaction Validator
# ============================================================

print("=== Smart Transaction Validator ===\n")

# --- Inputs with Validation ---
while True:
    try:
        amount = float(input("Transaction amount (Rs): "))
        if amount <= 0:
            print("  Error: Amount must be positive.")
            continue
        break
    except ValueError:
        print("  Error: Enter a valid number.")

while True:
    category = input("Category (food/travel/electronics/other): ").strip().lower()
    if category in ("food", "travel", "electronics", "other"):
        break
    print("  Error: Enter food, travel, electronics, or other.")

while True:
    try:
        hour = int(input("Hour of transaction (0-23): "))
        if not (0 <= hour <= 23):
            print("  Error: Must be between 0 and 23.")
            continue
        break
    except ValueError:
        print("  Error: Enter a valid integer.")

while True:
    try:
        daily_spent = float(input("Amount already spent today (Rs): "))
        if daily_spent < 0:
            print("  Error: Cannot be negative.")
            continue
        break
    except ValueError:
        print("  Error: Enter a valid number.")

# --- VIP Mode (Bonus Enhancement) ---
vip_input = input("VIP account? (yes/no): ").strip().lower()
is_vip = vip_input == "yes"

# Ternary operator to set limits dynamically
multiplier = 2 if is_vip else 1

SINGLE_LIMIT      = 50000  * multiplier
DAILY_LIMIT       = 100000 * multiplier
FOOD_LIMIT        = 5000   * multiplier
ELECTRONICS_LIMIT = 30000  * multiplier

# --- Summary ---
print(f"\n{'[VIP MODE — all limits doubled]' if is_vip else '[Standard Mode]'}")
print(f"Transaction: Rs.{amount:.0f} | {category} | {hour:02d}:00 | Daily so far: Rs.{daily_spent:.0f}\n")

# --- TODO 1: Single transaction limit — BLOCK (overrides everything) ---
if amount > SINGLE_LIMIT:
    print(f"BLOCKED: Exceeds single transaction limit of Rs.{SINGLE_LIMIT:,.0f}.")

# --- TODO 2: Daily spending limit — BLOCK ---
elif daily_spent + amount > DAILY_LIMIT:
    print(f"BLOCKED: Total daily spend Rs.{daily_spent + amount:,.0f} exceeds daily limit of Rs.{DAILY_LIMIT:,.0f}.")

# --- TODO 3: Unusual hours — FLAG ---
elif hour < 6 or hour >= 23:
    print(f"FLAGGED: Unusual transaction hour ({hour:02d}:00). Transactions before 6 AM or after 11 PM are suspicious.")

# --- TODO 4: Category-specific limits — FLAG ---
elif category == "food" and amount >= FOOD_LIMIT:
    print(f"FLAGGED: Food transaction Rs.{amount:,.0f} exceeds category limit of Rs.{FOOD_LIMIT:,.0f}.")

elif category == "electronics" and amount >= ELECTRONICS_LIMIT:
    print(f"FLAGGED: Electronics Rs.{amount:,.0f} exceeds category limit of Rs.{ELECTRONICS_LIMIT:,.0f}.")

# --- TODO 5: All clear — APPROVED ---
else:
    print("APPROVED ✅")
    print(f"Transaction of Rs.{amount:,.0f} for {category} at {hour:02d}:00 passed all checks.")
