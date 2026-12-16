# Py & Furious: AlphaBot Drift
## Who we are?
We are two students from class 5BROB at IIS Mario Delpozzo:
- I'm Giada Parola, I'm 18 and in this team I work on organizing the project.
- I'm Sheick Traore, I'm 18 and in this team I work on the code.

## The Alphabot
The AlphaBot robot is a mobile, modular, and programmable robotics platform designed to teach the principles of robotics, electronics, and coding in schools and maker communities.

## Our project
### Presentation of the project
Py & Furious: AlphaBot Drift is an educational project designed to develop specific skills, such as using Python to program the AlphaBot, controlling its movement—including speed variations—managing sensors, and managing access via a login system supported by a database. The project consists of several parts; starting with a “simple” code base, a new element was added each time. The first program moves the AlphaBot in different directions to form a square. Building on this foundation, work was done to make it controllable by typing commands directly into the robot’s shell (“forward,” “backward,” “right,” or “left”). This control method was later replaced by the “WASD” keys on the keyboard, and speed control was added using the up and down arrow keys. Subsequently, sensor management was implemented, allowing the robot to stop when an obstacle is detected. Finally, the login system was managed using a database, resulting in a complete and efficient codebase in various respects—a product of the skills acquired by the group.

### What we did
The forst day of the project, we tried to understand how the lib/AlphaBot.py library - which our professors gave us — worked. To do this, we wrote a program that made the AlphaBot move in such a way as to form a square (quadrato/quadrato.py). We also wrote a client-server application designed to move the robot based on the direction specified by the client (computer): "avanti", "indietro", "destra" or "sinistra" (simple_move/Client.py - simple_move/Server.py).

