import numpy as np
import random

grid= [
    [5,3,0,0,7,0,0,0,0],
    [6,0,0,0,9,5,0,0,0],
    [0,9,8,0,0,0,0,6,0],
    [8,0,0,0,6,0,0,0,3],
    [4,0,0,8,0,3,0,0,1],
    [7,0,0,0,2,0,0,0,6],
    [0,6,0,0,0,0,2,8,0],
    [0,0,0,0,1,9,0,0,5],
    [0,0,0,0,8,0,0,0,0]
]


def possible(row,col,num):
    global grid 
    for i in range(0,9):
        if grid[row][i]==num:
            return False

    for i in range(0,9):
        if grid[i][col]==num:
            return False

    x0 = (col//3)*3
    y0 = (row//3)*3

    for i in range(0,3):
        for j in range(0,3):
            if grid[y0+1][x0+j]==num:
                return False

    return True

def solve():
    global grid
    for row in range(0,9):
        for col in range(0,9):
            if grid[row][col]==0:
                nums=[1,2,3,4,5,6,7,8,9]
                random.shuffle(nums)

                for num in nums:
                    if possible(row,col,num):
                        grid[row][col]=num
                        if solve():
                            return True
                        grid[row][col]=0

                return False
    
    for r in grid:
        print(r)
    return True



solve()
