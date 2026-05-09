# Task 2b - Nairobi Sub-Counties Colouring (Minimum Colors)

print("=== TASK 2B - NAIROBI SUB-COUNTIES MAP COLOURING ===")

# Nairobi 17 sub-counties and their neighbors
nairobi_neighbors = {
    'Westlands':        ['Kasarani', 'Starehe', 'Dagoretti North'],
    'Dagoretti North':  ['Westlands', 'Dagoretti South', 'Langata'],
    'Dagoretti South':  ['Dagoretti North', 'Langata', 'Kibra'],
    'Langata':          ['Dagoretti North', 'Dagoretti South', 'Kibra', 'Roysambu'],
    'Kibra':            ['Dagoretti South', 'Langata', 'Makadara', 'Embakasi West'],
    'Roysambu':         ['Langata', 'Kasarani', 'Ruaraka'],
    'Kasarani':         ['Westlands', 'Roysambu', 'Ruaraka', 'Embakasi North'],
    'Ruaraka':          ['Roysambu', 'Kasarani', 'Embakasi North'],
    'Embakasi South':   ['Embakasi West', 'Embakasi Central', 'Makadara'],
    'Embakasi West':    ['Kibra', 'Embakasi South', 'Embakasi Central'],
    'Embakasi Central': ['Embakasi West', 'Embakasi South', 'Embakasi East'],
    'Embakasi East':    ['Embakasi Central', 'Embakasi North'],
    'Embakasi North':   ['Kasarani', 'Ruaraka', 'Embakasi East'],
    'Makadara':         ['Kibra', 'Embakasi South', 'Starehe'],
    'Kamukunji':        ['Starehe', 'Makadara'],
    'Starehe':          ['Westlands', 'Makadara', 'Kamukunji'],
    'Mathare':          ['Kasarani', 'Ruaraka']
}

print(f"\nTotal sub-counties: {len(nairobi_neighbors)}")
print("Finding minimum number of colors needed...\n")

def color_map(neighbors_map):
    for num_colors in range(1, len(neighbors_map) + 1):
        colors = [f'Color{i+1}' for i in range(num_colors)]
        print(f"Trying with {num_colors} color(s)...")

        def is_valid(region, color, assignment):
            for nb in neighbors_map[region]:
                if nb in assignment and assignment[nb] == color:
                    return False
            return True

        def backtrack(assignment):
            if len(assignment) == len(neighbors_map):
                return assignment
            unassigned = [r for r in neighbors_map if r not in assignment]
            region = unassigned[0]
            for color in colors:
                if is_valid(region, color, assignment):
                    assignment[region] = color
                    result = backtrack(assignment)
                    if result:
                        return result
                    del assignment[region]
            return None

        result = backtrack({})
        if result:
            print(f"\n{'='*45}")
            print(f"MINIMUM COLORS NEEDED: {num_colors}")
            print(f"{'='*45}")
            for sub_county, color in result.items():
                print(f"  {sub_county:20} --> {color}")

            print("\nVerifying solution...")
            all_ok = True
            for region in neighbors_map:
                for neighbor in neighbors_map[region]:
                    if result[region] == result[neighbor]:
                        print(f"  ERROR: {region} and {neighbor} conflict!")
                        all_ok = False
            if all_ok:
                print("  All sub-counties verified! No conflicts found ✓")
            return result
        else:
            print(f"  {num_colors} color(s) not enough, trying more...")

color_map(nairobi_neighbors)
print("\n=== TASK 2B COMPLETE ===")