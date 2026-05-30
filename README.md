Procedural Catan Board Generator

A Python project that generates playable Settlers of Catan boards and visualizes them using Matplotlib.

I built this project to explore procedural generation, hex-grid coordinate systems, and board-game balancing algorithms. The current version creates complete Catan boards with the standard resource distribution, number tokens, ocean tiles, and ports.

Features

* Generates the standard 19-tile Catan board layout
* Uses the official resource distribution:
    * 4 Wood
    * 4 Sheep
    * 4 Wheat
    * 3 Brick
    * 3 Ore
    * 1 Desert
* Assigns number tokens while skipping the desert
* Renders ocean tiles and ports around the board
* Visualizes the board using Matplotlib
* Uses cube-coordinate hex grids for board generation

Example Output

(Add a screenshot here once available.)

Tech Stack

* Python
* NumPy
* Matplotlib

Running the Project

Clone the repository:

git clone [https://github.com/YOUR_USERNAME/catan-generator.git](https://github.com/AlYousif-dev/Catan_Board_generator-4-player-)
cd catan-generator

Install dependencies:
pip install -r requirements.txt

Run the generator:
python Catan_board_generator.py

Why I Built This

Many online Catan generators rely on pure randomness, which can produce boards with unfair resource distribution or overly strong starting positions.

I wanted to build a generator that keeps the randomness of Catan while introducing rules and filters that create more balanced and competitive games.

The current version focuses on board generation and visualization. Future versions will add fairness constraints and board-quality evaluation.

Future Improvements

* Prevent adjacent 6 and 8 number tokens
* Reduce excessive resource clustering
* Add board fairness scoring
* Generate boards using configurable balancing rules
* Export boards as images
* Support Catan expansions

Project Status

Current version: MVP

The foundation for board generation and rendering is complete. Development is now focused on implementing balancing algorithms that make generated boards fairer than a purely random layout.__pycache__/ # Catan_Board_generator-4-player-
