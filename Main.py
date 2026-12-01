import numpy as np
import tkinter as tk
from PIL import Image, ImageTk
from tkinter import PhotoImage
size = (100,150)
paused = False
grid = np.zeros(size, dtype=np.uint8)
grid[0, 1] = grid[1, 2] = grid[2, 0] = grid[2, 1] = grid[2, 2] = 1
def getFrame():
    global grid
    newgrid = grid.copy()
    for (x,y), value in np.ndenumerate(grid):
        aliveCount = 0
        #print(f"Cell: ({x}, {y}) {value}")
        #E
        if  x < size[0]-1 and grid[x+1][y]:
            aliveCount+=1
        #SE
        if  x < size[0]-1 and y > 0 and grid[x+1][y-1]:
            aliveCount+=1
        #S
        if  y > 0 and grid[x][y-1]:
            aliveCount+=1
        #SW
        if  x > 0 and y > 0 and grid[x-1][y-1]:
            aliveCount+=1
        #W
        if  x > 0 and grid[x-1][y]:
            aliveCount+=1
        #N
        if y < size[1]-1 and grid[x][y+1]:
            aliveCount+=1
        #NW
        if x > 0 and y < size[1]-1 and grid[x-1][y+1]:
            aliveCount+=1
        #NE
        if x < size[0]-1 and y < size[1]-1 and grid[x+1][y+1]:
            aliveCount+=1

        if value:
            if aliveCount < 2:
                newgrid[x][y]=0
            elif aliveCount > 3:
                newgrid[x][y]=0
        else:
            if aliveCount == 3:
                newgrid[x][y]=1

    grid = newgrid

def showimage(photoimage:ImageTk.PhotoImage):
    if not paused:
        getFrame()
    image  = Image.fromarray(grid*255, "L").resize(resolution, Image.Resampling.NEAREST)
    photoimage.paste(image)
    label1.image = photoimage #type:ignore
    label1["image"] = photoimage
    root.after(33, lambda:showimage(photoimage))
    


resolution = (1600,900)
root = tk.Tk()
root.geometry(f"{resolution[0]+50}x{resolution[1]+100}")
root.configure(bg="white")
def show_coordinates(event):
    xCoord = event.x
    yCoord = event.y
    localXCoord = int(xCoord * kX)
    localYCoord = int(yCoord * kY)
    coord_label.config(text=f"Mouse Cell Coordinates: X={localXCoord}, Y={localYCoord}")

def setCell(event):
    global grid
    xCoord = event.x
    yCoord = event.y
    localXCoord = min(int(xCoord * kX), grid.shape[1]-1)
    localYCoord = min(int(yCoord * kY), grid.shape[0]-1)
    grid[localYCoord][localXCoord] = 1
def keyPress(event):
    global paused
    print(event.char)
    if event.char == " ":
        paused = not paused


# Label to display the result
coord_label = tk.Label(root, text="Mouse Coordinates: X=0, Y=0", font=("Arial", 14, "bold"))
coord_label.pack()
label1 = tk.Label(root, bg="white")
label1.pack()
label1.bind("<Motion>", show_coordinates)
label1.bind("<Button-1>", setCell)
root.bind("<KeyPress>", keyPress)
kX = grid.shape[1] / resolution[0]
kY = grid.shape[0] / resolution[1]
photoimage = ImageTk.PhotoImage(Image.new("L", resolution, 0))#type:ignore
showimage(photoimage)
root.mainloop()


