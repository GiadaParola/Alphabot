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
On the first day of the project, we tried to understand how the ./lib/AlphaBot.py library - which our professors gave us — worked. To do this, we wrote a program that made the AlphaBot move in such a way as to form a square (./quadrato/quadrato.py). We also wrote a client-server application designed to move the robot based on the direction specified by the client (computer): "avanti", "indietro", "destra" or "sinistra" (./client_server/simple_move/Client.py - ./client_server/simple_move/Server.py).

On the second day, we replaced the handwritten commands with keyboard keys (./client_server/wasd_move/Client_wasd.py - ./client_server/wasd_move/Server.py): w (forward), a (left), s (backward), and d (right). To do this, we used the pynput library. We also added speed control using the up (fast) and down (slow) arrow keys (./client_server/wasd_velocity_move/client_wasd_v.py - ./client_server/wasd_velocity_move/server_wasd_v.py).

On the third day, we worked on the sensors. We used sensors that detect whether there are any obstacles in the Alphabot’s path so that if the robot detects an obstacle, it stops (./client_server/sensor/client_sensor.py - ./client_server/sensor/server_sensor.py). That same day, we started thinking about how to add a login feature to access the Alphabot.

On the fourth day, we wrote the login code. To do this, we used the sqlite3 library because we needed a database (./client_server/login/client_login.py - ./client_server/login/server_login.py) to store usernames and passwords. We created a database with some test usernames and passwords so we could test our code (./client_server/login/Autenticazione.db).
