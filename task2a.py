# Task 2a - Australia Map Colouring 

print("=== TASK 2A - AUSTRALIA MAP COLOURING ===")

# Define regions and their neighbors
neighbors = {
    'WA':  ['NT', 'SA'],
    'NT':  ['WA', 'SA', 'QLD'],
    'SA':  ['WA', 'NT', 'QLD', 'NSW', 'VIC'],
    'QLD': ['NT', 'SA', 'NSW'],
    'NSW': ['SA', 'QLD', 'VIC'],
    'VIC': ['SA', 'NSW'],
    'TAS': []
}

# Only 3 colours allowed
COLORS = ['Blue', 'Red', 'Green']

print("\nRegions to colour:", list(neighbors.keys()))
print("Colors available:", COLORS)
print("Rule: No two neighboring regions can share the same color\n")

# Check if a color is valid for a region
def is_valid(region, color, assignment):
    for neighbor in neighbors[region]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True

# Backtracking algorithm
def backtrack(assignment):
    # If all regions are colored, we are done
    if len(assignment) == len(neighbors):
        return assignment

    # Pick next uncolored region
    unassigned = [r for r in neighbors if r not in assignment]
    region = unassigned[0]

    # Try each color
    for color in COLORS:
        if is_valid(region, color, assignment):
            assignment[region] = color
            print(f"  Trying: {region} = {color}")
            result = backtrack(assignment)
            if result:
                return result
            del assignment[region]
            print(f"  Backtracking on {region}...")

    return None

print("Solving...")
solution = backtrack({})

print("\n" + "="*40)
print("SOLUTION FOUND!")
print("="*40)
for region, color in solution.items():
    print(f"  {region:5} --> {color}")

print("\nVerifying no two neighbors share a color:")
all_ok = True
for region in neighbors:
    for neighbor in neighbors[region]:
        if solution[region] == solution[neighbor]:
            print(f"  ERROR: {region} and {neighbor} both have {solution[region]}!")
            all_ok = False
if all_ok:
    print("  All regions verified! No conflicts found ✓")

print("\n=== TASK 2A COMPLETE ===")