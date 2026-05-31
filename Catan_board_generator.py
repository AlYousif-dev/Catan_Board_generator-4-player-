import random
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import RegularPolygon
from collections import deque


# Hex adjacency vectors in cube coordinates
NEIGHBORS = [
    (1, -1, 0), (1, 0, -1), (0, 1, -1),
    (-1, 1, 0), (-1, 0, 1), (0, -1, 1)
]
def calculate_fairness_score(catan_board, resource_assignments, number_assignments):
    """
    Calculates a fairness score for a generated Catan board.
    Lower scores indicate a more balanced board.
    """

    score = 0
    board_set = set(catan_board)

    score_breakdown = {
        "red_adjacency": 0,
        "resource_adjacency": 0,
        "resource_clusters": 0,
        "production_imbalance": 0
    }

    # =====================================================
    # Rule 1: Adjacent 6/8 Tokens
    # =====================================================

    visited_pairs = set()

    for c1 in catan_board:
        for dx, dy, dz in NEIGHBORS:

            c2 = (
                c1[0] + dx,
                c1[1] + dy,
                c1[2] + dz
            )

            if c2 not in board_set:
                continue

            pair = tuple(sorted((c1, c2)))

            if pair in visited_pairs:
                continue

            visited_pairs.add(pair)

            n1 = number_assignments[c1]
            n2 = number_assignments[c2]

            if n1 in (6, 8) and n2 in (6, 8):
                score += 10
                score_breakdown["red_adjacency"] += 10

    # =====================================================
    # Rule 2: Same Resource Adjacencies
    # =====================================================

    visited_pairs.clear()

    for c1 in catan_board:

        if resource_assignments[c1] == "Desert":
            continue

        for dx, dy, dz in NEIGHBORS:

            c2 = (
                c1[0] + dx,
                c1[1] + dy,
                c1[2] + dz
            )

            if c2 not in board_set:
                continue

            pair = tuple(sorted((c1, c2)))

            if pair in visited_pairs:
                continue

            visited_pairs.add(pair)

            if resource_assignments[c1] == resource_assignments[c2]:
                score += 1
                score_breakdown["resource_adjacency"] += 1

    # =====================================================
    # Rule 3: Resource Cluster Penalties
    # =====================================================

    visited = set()

    for start_hex in catan_board:

        if start_hex in visited:
            continue

        resource = resource_assignments[start_hex]

        if resource == "Desert":
            visited.add(start_hex)
            continue

        cluster_size = 0

        queue = deque([start_hex])
        visited.add(start_hex)

        while queue:

            current = queue.popleft()
            cluster_size += 1

            for dx, dy, dz in NEIGHBORS:

                neighbor = (
                    current[0] + dx,
                    current[1] + dy,
                    current[2] + dz
                )

                if neighbor not in board_set:
                    continue

                if neighbor in visited:
                    continue

                if resource_assignments[neighbor] != resource:
                    continue

                visited.add(neighbor)
                queue.append(neighbor)

        cluster_penalty = 0

        if cluster_size == 3:
            cluster_penalty = 5
        elif cluster_size == 4:
            cluster_penalty = 15
        elif cluster_size >= 5:
            cluster_penalty = 30

        score += cluster_penalty
        score_breakdown["resource_clusters"] += cluster_penalty

    # =====================================================
    # Rule 4: Resource Production Balance
    # =====================================================

    TOKEN_WEIGHTS = {
        2: 1,
        3: 2,
        4: 3,
        5: 4,
        6: 5,
        8: 5,
        9: 4,
        10: 3,
        11: 2,
        12: 1
    }

    resource_totals = {
        "Wood": 0,
        "Sheep": 0,
        "Wheat": 0,
        "Brick": 0,
        "Ore": 0
    }

    for coord in catan_board:

        resource = resource_assignments[coord]
        token = number_assignments[coord]

        if resource == "Desert":
            continue

        resource_totals[resource] += TOKEN_WEIGHTS[token]

    production_values = list(resource_totals.values())

    imbalance_penalty = float(np.std(production_values))

    score += imbalance_penalty
    score_breakdown["production_imbalance"] = round(
        imbalance_penalty, 2
    )

    print("\n=== Fairness Breakdown ===")
    for category, value in score_breakdown.items():
        print(f"{category}: {value}")

    return round(score, 2)


def draw_board(land_board, resource_assignments, number_assignments, water_board, port_assignments):
    color_palette = {
        "Wood": "#228B22",
        "Sheep": "#7CFC00",
        "Wheat": "#FFD700",
        "Brick": "#B22222",
        "Ore": "#708090",
        "Desert": "#D2B48C"
    }
    
    radius = 2.0 / 3.0
    fig, ax = plt.subplots(1, figsize=(10, 10))
    ax.set_aspect('equal')

    def cube_to_cartesian(c):
        x_cube, y_cube, z_cube = c[0], c[1], c[2]
        x_cart = radius * np.sqrt(3.0) * (x_cube + z_cube / 2.0)
        y_cart = radius * (3.0 / 2.0) * z_cube
        return x_cart, y_cart

    # Render water frame and ports
    for c in water_board:
        x, y = cube_to_cartesian(c)
        
        hex_patch = RegularPolygon((x, y), numVertices=6, radius=radius, 
                                   orientation=np.radians(0), facecolor="#4682B4",
                                   alpha=0.6, edgecolor='k', linewidth=1.5)
        ax.add_patch(hex_patch)

        if c in port_assignments:
            port_label = port_assignments[c].replace(" ", "\n") 
            ax.text(x, y, port_label, ha='center', va='center', 
                    fontsize=10, fontweight='bold', color='black',
                    bbox=dict(facecolor='white', edgecolor='black', boxstyle='round,pad=0.2', alpha=0.8),
                    zorder=2)

    # Render land tiles and number tokens
    for c in land_board:
        x, y = cube_to_cartesian(c)
        color = color_palette[resource_assignments[c]]
        
        hex_patch = RegularPolygon((x, y), numVertices=6, radius=radius, 
                                   orientation=np.radians(0), facecolor=color,
                                   alpha=1.0, edgecolor='k', linewidth=2.0)
        ax.add_patch(hex_patch)

        token_number = number_assignments[c]
        if token_number is not None:
            text_color = 'red' if token_number in [6, 8] else 'black'
            ax.text(x, y, str(token_number), ha='center', va='center', 
                    fontsize=14, fontweight='bold', color=text_color,
                    bbox=dict(facecolor='white', edgecolor='black', boxstyle='circle,pad=0.4', alpha=0.85),
                    zorder=3)

    ax.autoscale_view()
    ax.axis('off')
    plt.show()

if __name__ == "__main__":

    THRESHOLD = 8.0
    attempts = 0

    # Generate static land board once
    catan_board = []
    map_radius = 2

    for x in range(-map_radius, map_radius + 1):
        for y in range(
            max(-map_radius, -x - map_radius),
            min(map_radius, -x + map_radius) + 1
        ):
            z = -x - y
            catan_board.append((x, y, z))

    # Generate static water frame once
    water_board = []

    for x in range(-3, 4):
        for y in range(
            max(-3, -x - 3),
            min(3, -x + 3) + 1
        ):
            z = -x - y

            if max(abs(x), abs(y), abs(z)) == 3:
                water_board.append((x, y, z))

    # Fixed port positions
    port_coords = [
        (0, 3, -3),
        (2, 1, -3),
        (3, -1, -2),
        (3, -3, 0),
        (1, -3, 2),
        (-1, -2, 3),
        (-3, 0, 3),
        (-3, 2, 1),
        (-2, 3, -1)
    ]
    NUM_BOARDS = 3
THRESHOLD = 3.0

accepted_boards = []

for board_num in range(NUM_BOARDS):

    attempts = 0

    while True:

        attempts += 1

        # =====================================================
        # Generate Resources
        # =====================================================

        resource_pool = (
            ["Wood"] * 4 +
            ["Sheep"] * 4 +
            ["Wheat"] * 4 +
            ["Brick"] * 3 +
            ["Ore"] * 3 +
            ["Desert"] * 1
        )

        random.shuffle(resource_pool)

        resource_assignments = {
            coord: resource_pool[idx]
            for idx, coord in enumerate(catan_board)
        }

        # =====================================================
        # Generate Number Tokens
        # =====================================================

        number_pool = [
            2,
            3, 3,
            4, 4,
            5, 5,
            6, 6,
            8, 8,
            9, 9,
            10, 10,
            11, 11,
            12
        ]

        random.shuffle(number_pool)

        number_assignments = {}

        for coord in catan_board:

            if resource_assignments[coord] == "Desert":
                number_assignments[coord] = None
            else:
                number_assignments[coord] = number_pool.pop()

        # =====================================================
        # Generate Ports
        # =====================================================

        port_pool = [
            "3:1",
            "3:1",
            "3:1",
            "3:1",
            "Wood 2:1",
            "Brick 2:1",
            "Sheep 2:1",
            "Wheat 2:1",
            "Ore 2:1"
        ]

        random.shuffle(port_pool)

        port_assignments = {
            coord: port_pool[idx]
            for idx, coord in enumerate(port_coords)
        }

        # =====================================================
        # Evaluate Fairness
        # =====================================================

        score = calculate_fairness_score(
            catan_board,
            resource_assignments,
            number_assignments
        )

        print(
            f"Board {board_num + 1} | "
            f"Attempt {attempts} | "
            f"Score = {score}"
        )

        if score <= THRESHOLD:

            print(
                f"Accepted Board {board_num + 1} "
                f"after {attempts} attempts "
                f"(Score: {score})"
            )

            accepted_boards.append({
                "score": score,
                "resources": resource_assignments.copy(),
                "numbers": number_assignments.copy(),
                "ports": port_assignments.copy()
            })

            break

# =====================================================
# Draw all accepted boards
# =====================================================

for i, board in enumerate(accepted_boards, start=1):

    print(
        f"\nDisplaying Board {i} "
        f"(Score: {board['score']})"
    )

    draw_board(
        catan_board,
        board["resources"],
        board["numbers"],
        water_board,
        board["ports"]
    )