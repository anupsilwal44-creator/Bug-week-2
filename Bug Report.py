

project = input(" Enter project name: ")
bug_id = input(" Enter bug ID: ")
description = input("Enter bug description: ")
severity = int(input(" Enter severity (1-5): "))
hours = float(input("Enter fixing hours: "))
rate = float(input("Enter hourly rate: $"))
reproducible = input("Is the bug reproducible ? (yes/no): ").lower()

fixcost = hours * rate
testhours = hours * 0.25
totalhours = hours + testhours
totalcost = totalhours * rate

critical = severity >= 4
longfix = hours > 8
expensive = totalcost > 1000
urgent = critical and reproducible == "yes"

print("\n--- BUG REPORT ---")
print(f"Project: {project}")
print(f"Bug ID: {bug_id}")
print(f"Description: {description}")
print(f"Severity: {severity}")
print(f"Reproducible: {reproducible}")

print(f"\nFix Cost: ${fixcost:.2f}")
print(f"Testing Time: {testhours:.2f} hours")
print(f"Total Time: {totalhours:.2f} hours")
print(f"Total Cost: ${totalcost:.2f}")

print(f"\nCritical: {critical}")
print(f"Will it Takes More than 8 hours: {longfix}")
print(f"Does it Cost More than $1000: {expensive}")
print(f"Urgent: {urgent}")
    