# Define tax brackets for each filing status
# Format: (upper_limit, rate)
brackets = {
    0: [(8350, 0.10), (33950, 0.15), (82250, 0.25), (171550, 0.28), (372950, 0.33), (float('inf'), 0.35)],  # Single
    1: [(16700, 0.10), (67900, 0.15), (137050, 0.25), (208850, 0.28), (372950, 0.33), (float('inf'), 0.35)],  # Married jointly
    2: [(8350, 0.10), (33950, 0.15), (68525, 0.25), (104425, 0.28), (186475, 0.33), (float('inf'), 0.35)],  # Married separately
    3: [(11950, 0.10), (45500, 0.15), (117450, 0.25), (190200, 0.28), (372950, 0.33), (float('inf'), 0.35)]  # Head of household
}

# Get user input
status = int(input("Enter filing status (0-Single, 1-Married Jointly, 2-Married Separately, 3-Head of Household): "))
income = float(input("Enter taxable income: "))

# Calculate tax
tax = 0
previous_limit = 0

for limit, rate in brackets[status]:
    if income > limit:
        # Tax the entire bracket
        tax += (limit - previous_limit) * rate
        previous_limit = limit
    else:
        # Tax the remaining income and stop
        tax += (income - previous_limit) * rate
        break

# Display result
print(f"Tax: ${tax:,.2f}")