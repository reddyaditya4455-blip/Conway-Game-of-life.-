import numpy as np
import matplotlib.pyplot as plt  # pyright: ignore[reportMissingImports]
import matplotlib.animation as animation
import sys, argparse

# intial variable to start the game
ON = 255
OFF = 0
Vals = [ON, OFF]

# Create Randam grid in the plane
def randomGrid(N):
    """Retuns the grid of NxN random values"""
    return np.random.choice(Vals, N*N, p=[0.2, 0.8]).reshape(N, N)

# Add Glider to the grid.
def addGlider (i, j, grid , N):
    """ Adds a glider with top left cell at (i, j) """
    glider = np.array([[0, 0, 255], 
                       [255, 0, 255], 
                       [0, 255, 255]])
    grid[i:i+3, j:j+3] = glider


def update(FrameNUM, img, grid, N):
    # Copy the grid so we can calculate the next generation
    newGrid = grid.copy()

    for i in range(N):
        for j in range(N):

            # Calculate the 8 neighbours
            total = int((
                grid[i, (j-1) % N] +
                grid[i, (j+1) % N] +
                grid[(i-1) % N, j] +
                grid[(i+1) % N, j] +
                grid[(i-1) % N, (j-1) % N] +
                grid[(i-1) % N, (j+1) % N] +
                grid[(i+1) % N, (j-1) % N] +
                grid[(i+1) % N, (j+1) % N]
            ) / 255)

            # Rules of the Game of Life
            if grid[i, j] == ON:
                if total < 2 or total > 3:
                    newGrid[i, j] = OFF
            else:
                if total == 3:
                    newGrid[i, j] = ON

    # Update the animation
    print("Frame:", FrameNUM, "Change cells:", np.sum(grid != newGrid))

    img.set_data(newGrid)
    grid[:] = newGrid[:]
    return img

 
# Sending command line Argument to the program

# main () function
def main():
    # Command-line arguments are in sys.argv[1], sys.argv[2], ...
    # sys.argv[0] is the script name and can be ignored.

    # Parse arguments
    parser = argparse.ArgumentParser(
        description="Runs Conway's Game of Life Simulation"
    )

    # Add arguments
    parser.add_argument('--grid-size', dest='N', required=False)
    parser.add_argument('--mov-file', dest='movfile', required=False)
    parser.add_argument('--interval', dest='interval', required=False)
    parser.add_argument('--glider', action='store_true')

    args = parser.parse_args()

    # Set grid limit
    N = 100
    if args.N and int(args.N) > 8:
        N = int(args.N)

    # Set animation update interval
    updateInterval = 5
    if args.interval:
        updateInterval = int(args.interval)

    # Declare and initialize grid
    if args.glider:
        grid = np.zeros((N, N))
        addGlider(1, 1, grid, N)
        print(grid[1:4 , 1:4])
    else:
        grid = randomGrid(N)

    # Set up the animation
    fig, ax = plt.subplots() # pop up new window with the axes. 
    fig.canvas.manager.set_window_title ("Conway's Game of Life")
    img = ax.imshow(grid, cmap = "plasma" ,interpolation="nearest") # Handles the color and show the grid as a image.

    ani = animation.FuncAnimation(
        fig,
        update,
        fargs=(img, grid, N),
        frames=None,
        interval=updateInterval
    )

    plt.show()

    # Set up the output file
    if args.movfile:
        ani.save(
            args.movfile,
            fps=30,
            extra_args=['-vcodec', 'libx264']
        )
# call main
if __name__ == '__main__':
    main()