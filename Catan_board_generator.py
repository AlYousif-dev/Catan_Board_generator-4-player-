import random
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import RegularPolygon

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
    # Generate radius 2 land grid
    catan_board = []
    map_radius = 2 
    for x in range(-map_radius, map_radius + 1):
        for y in range(max(-map_radius, -x - map_radius), min(map_radius, -x + map_radius) + 1):
            z = -x - y
            catan_board.append((x, y, z))
            
    # Distribute resources
    resource_pool = (["Wood"] * 4 + ["Sheep"] * 4 + ["Wheat"] * 4 + 
                     ["Brick"] * 3 + ["Ore"] * 3 + ["Desert"] * 1)
    random.shuffle(resource_pool)
    resource_assignments = {coord: resource_pool[idx] for idx, coord in enumerate(catan_board)}

    # Distribute number tokens (skipping desert)
    number_pool = [2, 3, 3, 4, 4, 5, 5, 6, 6, 8, 8, 9, 9, 10, 10, 11, 11, 12]
    random.shuffle(number_pool)
    number_assignments = {}
    for coord in catan_board:
        if resource_assignments[coord] == "Desert":
            number_assignments[coord] = None
        else:
            number_assignments[coord] = number_pool.pop()

    # Generate radius 3 water frame
    water_board = []
    for x in range(-3, 4):
        for y in range(max(-3, -x - 3), min(3, -x + 3) + 1):
            z = -x - y
            if max(abs(x), abs(y), abs(z)) == 3:
                water_board.append((x, y, z))

    # Distribute ports on fixed perimeter coordinates
    port_pool = ["3:1", "3:1", "3:1", "3:1", "Wood 2:1", "Brick 2:1", "Sheep 2:1", "Wheat 2:1", "Ore 2:1"]
    random.shuffle(port_pool)
    
    port_coords = [
        (0, 3, -3), (2, 1, -3), (3, -1, -2), (3, -3, 0), (1, -3, 2), 
        (-1, -2, 3), (-3, 0, 3), (-3, 2, 1), (-2, 3, -1)
    ]
    port_assignments = {coord: port_pool[idx] for idx, coord in enumerate(port_coords)}

    draw_board(catan_board, resource_assignments, number_assignments, water_board, port_assignments)