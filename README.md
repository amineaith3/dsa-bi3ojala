# DSA Exam Master

A comprehensive, responsive educational web application to help university students master Data Structures and Algorithms.

## Features
- **100 Curated Questions**: Covering 21 essential DSA topics (Big O, Trees, Graphs, DP, etc.)
- **Practice Mode**: Filter by specific topics and get instant feedback with detailed explanations.
- **Quiz Mode**: Randomized quick quizzes to test your knowledge on the go.
- **Exam Mode**: A full 100-question timed exam that simulates a real university final.
- **Detailed Analytics Dashboard**: Track your accuracy, exams taken, and weakest/strongest topics.
- **Study Notes**: Comprehensive study materials including definitions, formulas, and common exam traps.
- **Complexity Cheat Sheet**: O-notation reference for common operations across all major data structures.

## Technology Stack
- HTML5
- CSS3 (Vanilla, custom CSS variables, theming)
- JavaScript (Vanilla ES6+)
- Data stored locally in JSON files

## How to Run Locally

Since this application fetches JSON files locally, simply double-clicking the `index.html` file might result in a CORS (Cross-Origin Resource Sharing) error on some browsers.

To run it properly, you can use any simple local HTTP server.

**Option 1: Using Python (Recommended)**
1. Open your terminal or command prompt.
2. Navigate to the project directory (`cd path/to/dsa-exam-master`).
3. Run the following command:
   ```bash
   python -m http.server 8000
   ```
4. Open your browser and go to `http://localhost:8000`.

**Option 2: Using Node.js (npx)**
1. Open your terminal.
2. Navigate to the project directory.
3. Run:
   ```bash
   npx serve .
   ```
4. Open your browser to the provided localhost URL.

**Option 3: VS Code Live Server**
If you use Visual Studio Code, you can install the "Live Server" extension, right-click on `index.html`, and select "Open with Live Server".

## Design
This project features a modern, clean UI with:
- Glassmorphism effects
- Smooth dynamic background animations
- Fully responsive layout for Desktop, Tablet, and Mobile
- Built-in Dark and Light mode toggle

Happy Studying!
