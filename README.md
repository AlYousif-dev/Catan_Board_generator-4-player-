# Procedural Catan Board Generator

A Python project that generates and visualizes playable Settlers of Catan boards.

Unlike many online Catan generators that rely entirely on random placement, this project aims to create boards that are both random and balanced. The long-term goal is to apply fairness constraints and board evaluation metrics to reduce unbalanced resource distribution and overly strong starting positions.

## Features

- Generates the standard 19-tile Catan board layout
- Uses the official resource distribution:
  - 4 Wood
  - 4 Sheep
  - 4 Wheat
  - 3 Brick
  - 3 Ore
  - 1 Desert
- Assigns number tokens while skipping the desert tile
- Renders ocean tiles and ports
- Uses cube-coordinate hex grids for board generation
- Visualizes the board with Matplotlib

## Example Output

Add a screenshot here.

## Tech Stack

- Python
- NumPy
- Matplotlib

## Running the Project

Clone the repository:

bash git clone https://github.com/AlYousif-dev/Catan_Board_generator-4-player-.git cd Catan_Board_generator-4-player- 

Install dependencies:

bash pip install -r requirements.txt 

Run the generator:

bash python Catan_board_generator.py 

## Why I Built This

Many online Catan generators focus only on randomness. While this produces valid boards, it can also create games with heavily clustered resources, adjacent high-probability number tokens, or other layouts that feel unfair.

I built this project to explore procedural generation while creating a tool that can generate more balanced and competitive Catan boards through configurable fairness rules.

## Roadmap

- Prevent adjacent 6 and 8 number tokens
- Reduce excessive resource clustering
- Add board fairness scoring
- Support configurable balancing rules
- Export generated boards as images
- Support Catan expansions

## Project Status

Current Status: MVP Complete

The board generation and rendering systems are functional. Future development will focus on implementing balancing algorithms and fairness filters to improve board quality beyond pure random generation.
