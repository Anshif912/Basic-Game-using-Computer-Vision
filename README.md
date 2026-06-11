Fishing Master

A simple arcade-style fishing game built using Python, OpenCV, and NumPy. Control a fishing net, catch fish to earn points, avoid trash, and survive as long as possible while the game gradually becomes more challenging.

Overview

Fishing Master is a beginner-friendly game that demonstrates core game development concepts such as:

Real-time game loops
Collision detection
Keyboard controls
Score tracking
Difficulty progression
Object spawning and movement
Features
Catch fish to increase your score
Golden fish provide bonus points
Trash items reduce lives
Increasing game difficulty based on score
Life system and game-over screen
Ocean-themed interface
Gameplay Rules
Object	Effect
Fish	+1 Point
Golden Fish	+5 Points
Trash	Lose 1 Life
Missed Fish	Lose 1 Life

The game ends when all lives are lost.

Controls
Key	Action
A	Move Left
D	Move Right
Q	Quit Game
Technologies Used
Python 3
OpenCV
NumPy
Installation
Clone the Repository
git clone https://github.com/Anshif912/Basic-Game-using-Computer-Vision.git
Install Dependencies
pip install opencv-python numpy
Run the Game
python fishing_master.py
Project Structure
Fishing-Master/
│
├── game.py
├── README.md

Difficulty System

The game becomes progressively harder as the score increases:

Falling objects move faster
Player reaction time becomes more important
Higher scores require greater precision
Learning Outcomes

This project demonstrates:

Basic game development concepts
Event handling with keyboard input
Collision detection techniques
Real-time rendering with OpenCV
Dynamic difficulty adjustment
Future Enhancements
High score system
Sound effects and background music
Animated fish sprites
Start menu and restart option
Power-ups and special items
Local leaderboard support


Fishing Master is a lightweight game project designed for learning Python game development and computer vision-based graphics using OpenCV.
