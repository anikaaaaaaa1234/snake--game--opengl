OpenGL Snake Game

Overview:

A classic Snake game developed using PyOpenGL, GLUT, and a 2D orthographic projection.  
Built as a desktop graphics application and packaged for simple distribution.

Getting Started (For Players):

- Download the latest Windows build from the **Releases** section.
- Extract the package and run `snake_game.exe`.

Controls:

- **Arrow Keys**  → Change movement direction (Up / Down / Left / Right)
- **R**           → Restart the game after Game Over
- **Close Window** → Exit the game

System Requirements:

- GPU drivers with **OpenGL support (3.0+)**
- Runs on most modern integrated or dedicated GPUs

Development Notes:

- The repository tracks only the core source (`snake_game.py` and README)
- Build artifacts (`build/`, `dist/`, `.spec` file) are auto-generated and excluded from version control
- Rendering uses 2D grid-aligned coordinates with orthographic projection (`glOrtho`)
- Input handled using standard GLUT callback listeners

Credits:

Developer: **Anika Ferdous**  
Project Type: OpenGL Desktop Game  
 
