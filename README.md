# 🎮 Tic-Tac-Toe AI

An interactive **Human vs AI Tic-Tac-Toe game** built with Python and Streamlit. The project demonstrates two Artificial Intelligence search algorithms — **Minimax** and **Alpha-Beta Pruning** — and compares their performance while the game is being played.

## ✨ Features

- Play the classic 3×3 Tic-Tac-Toe game against an AI opponent.
- Choose between the **Minimax** and **Alpha-Beta Pruning** algorithms.
- Choose who makes the first move: Human or AI.
- View the current game status and score for Human wins, AI wins, and draws.
- Compare both algorithms on the same board position.
- View performance information, including:
  - Best move selected
  - Evaluation score
  - Number of search nodes explored
  - Execution time
- Review move history and game analysis.
- View the project's **About** and **How It Works** pages.
- Responsive interface with a custom dark, neon-style design.

## 🛠️ Technologies Used

- **Python** — game logic and AI algorithms
- **Streamlit** — interactive web application
- **HTML, CSS and SVG** — custom interface and visual elements
- **Python standard library** — timing and supporting functionality

## 📁 Project Structure

The application is organized into separate frontend and backend folders:

```text
tic-tac-toe-ai/
│
├── backend/
│   ├── minimax.py
│   └── alpha_beta.py
│
├── frontend/
│   ├── main.py
│   └── ui.py
│
├── requirements.txt
└── README.md
```

### 📄 File Description

| File | Description |
|---|---|
| `backend/minimax.py` | Defines the board symbols, winning combinations, available moves, winner checking, and the Minimax algorithm. |
| `backend/alpha_beta.py` | Implements Alpha-Beta Pruning to find the AI's best move while reducing unnecessary search. |
| `frontend/main.py` | Runs the Streamlit application, manages game state and player actions, runs AI turns, and collects algorithm performance data. |
| `frontend/ui.py` | Contains the user interface, SVG graphics, CSS styling, navigation, game screen, settings, About page, How It Works page, and analysis screen. |
| `requirements.txt` | Lists the Python packages required to run the project. |

## 🧠 How the AI Works

### 1️⃣ Minimax Algorithm

Minimax is a decision-making algorithm used in two-player games. It explores possible future moves and chooses the move that gives the AI the best possible outcome, assuming the human player also makes optimal decisions.

- The AI (`O`) tries to maximize the score.
- The Human (`X`) tries to minimize the score.
- A win for the AI receives a positive score.
- A win for the Human receives a negative score.
- A draw receives a score of zero.

### 2️⃣ Alpha-Beta Pruning

Alpha-Beta Pruning is an optimization of the Minimax algorithm. It uses two values, **Alpha** and **Beta**, to identify branches that cannot affect the final decision. Those branches are skipped.

It aims to select the same optimal move as Minimax while exploring fewer nodes in many positions.

### 3️⃣ Performance Comparison

During an AI turn, the application evaluates the current board using both algorithms. It records each algorithm's selected move, score, explored nodes, and execution time. The selected algorithm then makes the AI's move.

The Analysis page presents the collected results through summaries, move-by-move comparisons, charts, and move history.

## ⚙️ Installation and Setup

### 📌 Prerequisites

- Python 3.9 or later
- pip

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/abdullah-devcore/Tic-Tac-Toe-AI.git
```

### 2️⃣ Open the Project Folder

```bash
cd tic-tac-toe-ai
```

### 3️⃣ Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**macOS / Linux**
```bash
source venv/bin/activate
```

### 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

If you do not have a `requirements.txt` file yet, install Streamlit directly:

```bash
pip install streamlit
```

## 🚀 Run the Application

From the project's root directory, run:

```bash
streamlit run frontend/main.py
```

Streamlit will display a local address in the terminal. Open that address in your web browser to play the game.

> **Important:** Keep the folder structure shown above so that the frontend can import the backend modules correctly.

## 🕹️ How to Play

1. Open the application.
2. Select **Settings** to choose the AI algorithm.
3. Choose whether the Human or AI makes the first move.
4. Save the settings.
5. Open **Play Game** and press **Start Game**.
6. Play by selecting an empty cell on the 3×3 board.
7. Open **Analysis** to review algorithm performance and move history.

## 🎯 Project Objective

The objective of this project is to demonstrate how Artificial Intelligence search algorithms can be applied to a simple two-player game. It also provides a practical comparison of standard Minimax and its Alpha-Beta Pruning optimization by measuring explored nodes and execution time.

## 👨‍💻 Author

**abdullah-devcore**

## 📜 License

This project is intended for educational and learning purposes. Add a license to the repository if you plan to distribute or reuse the project publicly.
