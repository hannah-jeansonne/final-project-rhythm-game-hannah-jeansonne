# Rhythme Game
Final project for ANGM 2305

## Demo
Demo Video: https://youtu.be/oqrZ5SyiqPA

## GitHub Repository
GitHub Repo: https://github.com/hannah-jeansonne/final-project-rhythm-game-hannah-jeansonne.git

## Description
My project is a vertical scrolling rhythm game. It is intended to spawn tiles that fall to the bottom of the screen in a pattern that aligns with the beat of the song. When the tile reaches the key indicator at the bottom of the screen, the player is supposed to press the key designated to the column the tile is in: d, f, j, or k. If the key is pressed at the right time, the player's score is increased. At the end of the level, the player's score is displayed on an end screen along with a prompt to close the game using the escape key.

Inside the src folder, there is a project.py file with the main function that the game runs from. There is a  custom beat_map.py library that contains functions that can take a class containing a beat map and turns it into a readable .txt file. The speed_lvl.py file contains the beat map class for the level in my game. The speed_lvl.txt file is the readable .txt file generated from the class in speed_lvl.py. This .txt file is overwritten/updated each time the program is run. Finally, speed_lvl.mp3 is the music file that plays during the game.

In the future, the timing of the tiles falling still needs to be refined, and I would like to add a start screen that prompts the user to enter the level rather than playing automatically. There are multiple elements like the background that could use more visual updates to be more aesthetically appealing. Additionally, I would like to add more levels and a level option to the game for a greater experience. 

This project ended up being a lot more difficult for me than I expected. I had a lot of issues with the timing of the falling tiles and spawning the tiles in time with the beat of the song. There were less online resources than I expected of similar games in pygame so I struggled a lot with troubleshooting and trial and error. Because of this, I ended up unable to implement initially planned features like the start screen due to time. Overall, it was a good challenge, but I wish I had more time to work on my program to refine more details and create better visuals like I initially planned.

## Sources / Tutorials Referenced
Youtube tutorial: https://www.youtube.com/watch?v=u4Iq4niauCo
Other Project Referenced: https://github.com/blueSparrow2000/RhythmGameforPython.git