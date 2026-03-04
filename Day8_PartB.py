# ============================================================
# PART B: Indian Income Tax Calculator (New Regime FY 2024-25)
# ============================================================

print("=== Indian Income Tax Calculator (New Regime FY 2024-25) ===\n")

while True:
    try:
        gross_income = float(input("Enter Annual Income (Rs): "))
        if gross_income < 0:
            print("  Error: Income cannot be negative.")
            continue
        break
    except ValueError:
        print("  Error: Enter a valid number.")

STANDARD_DEDUCTION = 75000
taxable_income = max(0, gross_income - STANDARD_DEDUCTION)

print(f"\nGross Income       : Rs {gross_income:>12,.2f}")
print(f"Standard Deduction : Rs {STANDARD_DEDUCTION:>12,.2f}")
print(f"Taxable Income     : Rs {taxable_income:>12,.2f}\n")

# Slabs: (lower, upper, rate)
slabs = [
    (0,        300000,       0.00),
    (300000,   700000,       0.05),
    (700000,   1000000,      0.10),
    (1000000,  1200000,      0.15),
    (1200000,  1500000,      0.20),
    (1500000,  float('inf'), 0.30),
]

total_tax = 0
print(f"{'Slab':<25} {'Income in Slab':>18} {'Rate':>8} {'Tax':>15}")
print("-" * 70)

for lower, upper, rate in slabs:
    if taxable_income <= lower:
        break
    income_in_slab = min(taxable_income, upper) - lower
    tax_in_slab = income_in_slab * rate
    total_tax += tax_in_slab

    lower_label = f"{lower // 100000}L" if lower > 0 else "0"
    upper_label = f"{int(upper) // 100000}L" if upper != float('inf') else "∞"
    slab_label = f"Rs {lower_label} – {upper_label}"

    print(f"{slab_label:<25} Rs {income_in_slab:>14,.2f} {rate*100:>7.0f}%  Rs {tax_in_slab:>12,.2f}")

effective_rate = (total_tax / gross_income * 100) if gross_income > 0 else 0

print("-" * 70)
print(f"{'Total Tax':<44}          Rs {total_tax:>12,.2f}")
print(f"\nEffective Tax Rate : {effective_rate:.2f}%")
