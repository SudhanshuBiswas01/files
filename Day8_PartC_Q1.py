# ============================================================
# PART C — Q1: elif vs Multiple if Statements
# ============================================================

print("=== Q1: elif vs Multiple if ===\n")

score = 85
print(f"Input: score = {score}\n")

# --- Using multiple if (BUGGY LOGIC) ---
grade_if = None
if score >= 60:
    grade_if = 'D'
if score >= 70:
    grade_if = 'C'
if score >= 80:
    grade_if = 'B'
if score >= 90:
    grade_if = 'A'

print(f"Output using multiple if : '{grade_if}'")

# --- Using elif (CORRECT LOGIC) ---
if score >= 90:
    grade_elif = 'A'
elif score >= 80:
    grade_elif = 'B'
elif score >= 70:
    grade_elif = 'C'
elif score >= 60:
    grade_elif = 'D'
else:
    grade_elif = 'F'

print(f"Output using elif        : '{grade_elif}'")

# --- Explanation ---
print("""
--- Why the difference? ---

Multiple if:
  Every condition is checked independently.
  For score=85: 60✓→D, 70✓→C, 80✓→B, 90✗ → grade keeps OVERWRITING.
  Final value = last matched condition = 'B'. (Seems correct here by luck!)

elif:
  Once a condition is True, ALL remaining elif/else are SKIPPED.
  For score=85: 90✗ → 80✓ → grade='B'. Stops here. Clean and intentional.

Real danger of multiple if:
  If you reorder the conditions (e.g. descending), multiple if breaks completely
  because it ALWAYS overwrites. elif is ORDER-AWARE and safe.
""")
