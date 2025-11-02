# Rock Paper Scissors Tkinter Game

This project implements a simple Rock Paper Scissors game using the Tkinter library for the graphical user interface (GUI). The game allows players to compete against the computer, keeping track of scores and displaying results in a user-friendly manner.

## Project Structure

```
rock_paper_scissors_tk
├── src
│   ├── main.py          # Entry point of the application
│   ├── gui.py           # GUI management
│   ├── game.py          # Game logic and state management
│   └── __init__.py      # Marks the src directory as a package
├── tests
│   └── test_game.py     # Unit tests for game logic
├── requirements.txt      # Project dependencies
├── .gitignore            # Files and directories to ignore by Git
└── README.md             # Project documentation
```

## Requirements

To run this project, you need to have Python installed along with the Tkinter library. You can install the required dependencies by running:

```
pip install -r requirements.txt
```

## Running the Game

To start the game, navigate to the `src` directory and run the `main.py` file:

```
python main.py
```

## How to Play

1. Choose your move by clicking the corresponding button (Rock, Paper, or Scissors).
2. The computer will randomly select its move.
3. The result of the round will be displayed, along with the current score.
4. The game continues until you close the window.

## Contributing

Feel free to fork the repository and submit pull requests for any improvements or bug fixes.

## License

This project is open-source and available under the MIT License.