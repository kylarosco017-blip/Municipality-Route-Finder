"""
Municipality Route Finder: Graph Pathfinding Project
Language: Python
Algorithms: Breadth-First Search (BFS) and Depth-First Search (DFS)

This is a simplified, illustrative model for a selected area of
Gamay, Northern Samar. Verify/replace the sample location names and
connections with your team's chosen map before final submission.
"""

# Each key is a location (node). Its list contains directly connected
# locations (edges). The graph is undirected: roads can be traveled both ways.
GRAPH = {
    "Municipal Hall": [
        "Public Plaza",
        "Public Market",
        "Police Station",
    ],
    "Public Plaza": [
        "Municipal Hall",
        "Catholic Church",
        "Covered Court",
    ],
    "Public Market": [
        "Municipal Hall",
        "Transport Terminal",
        "Rural Health Unit",
    ],
    "Police Station": [
        "Municipal Hall",
        "Fire Station",
        "National High School",
    ],
    "Catholic Church": [
        "Public Plaza",
        "Central Elementary School",
    ],
    "Covered Court": [
        "Public Plaza",
        "National High School",
    ],
    "Transport Terminal": [
        "Public Market",
        "Barangay Hall A",
    ],
    "Rural Health Unit": [
        "Public Market",
        "Central Elementary School",
    ],
    "Fire Station": [
        "Police Station",
        "Barangay Hall B",
    ],
    "National High School": [
        "Police Station",
        "Covered Court",
        "Central Elementary School",
    ],
    "Central Elementary School": [
        "Catholic Church",
        "Rural Health Unit",
        "National High School",
    ],
    "Barangay Hall A": [
        "Transport Terminal",
        "Barangay Hall B",
    ],
    "Barangay Hall B": [
        "Barangay Hall A",
        "Fire Station",
    ],
    # Separate small component for demonstrating a search with no route
    # from the main group of locations in this simplified model.
    "Demo Area Park": [
        "Demo Area Chapel",
    ],
    "Demo Area Chapel": [
        "Demo Area Park",
    ],
}


def breadth_first_search(graph, start, destination):
    """Return a route with the fewest edges, or None if no route exists."""
    queue = [[start]]
    visited = {start}

    while queue:
        route = queue.pop(0)
        current = route[-1]

        if current == destination:
            return route

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(route + [neighbor])

    return None


def depth_first_search(graph, start, destination):
    """Return a valid route, or None if no route exists. Not always shortest."""
    stack = [[start]]
    visited = set()

    while stack:
        route = stack.pop()
        current = route[-1]

        if current == destination:
            return route

        if current not in visited:
            visited.add(current)

            # Reverse keeps the displayed exploration order consistent
            # with the order in GRAPH when using a stack (LIFO).
            for neighbor in reversed(graph[current]):
                if neighbor not in visited:
                    stack.append(route + [neighbor])

    return None


def find_location(user_input, locations):
    """Match a location without being case-sensitive."""
    cleaned_input = user_input.strip().casefold()

    for location in locations:
        if location.casefold() == cleaned_input:
            return location

    return None


def display_locations():
    print("\nAVAILABLE LOCATIONS")
    print("-" * 30)
    for number, location in enumerate(GRAPH.keys(), start=1):
        print(f"{number}. {location}")


def get_location(prompt):
    locations = list(GRAPH.keys())

    while True:
        answer = input(prompt)
        location = find_location(answer, locations)

        if location is not None:
            return location

        print("Location not found. Please choose a name from the list.")


def main():
    print("=" * 48)
    print("       MUNICIPALITY ROUTE FINDER")
    print("       Simplified Gamay Area Model")
    print("=" * 48)

    while True:
        display_locations()

        start = get_location("\nStarting point: ")
        destination = get_location("Destination: ")

        print("\nCHOOSE AN ALGORITHM")
        print("1. Breadth-First Search (BFS)")
        print("2. Depth-First Search (DFS)")

        choice = input("Enter your choice (1 or 2): ").strip()

        if choice == "1":
            route = breadth_first_search(GRAPH, start, destination)
            algorithm_name = "BFS"
        elif choice == "2":
            route = depth_first_search(GRAPH, start, destination)
            algorithm_name = "DFS"
        else:
            print("Invalid choice. Please enter 1 or 2.")
            continue

        print(f"\nRESULT USING {algorithm_name}")

        if route:
            print("Route found:")
            print(" -> ".join(route))
            print(f"Number of road connections: {len(route) - 1}")
        else:
            print("No route exists between the selected locations.")

        again = input("\nSearch for another route? (y/n): ").strip().casefold()
        if again != "y":
            print("\nThank you for using Municipality Route Finder!")
            break


if __name__ == "__main__":
    main()
