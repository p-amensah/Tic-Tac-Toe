gameover = False

grid = [['#', '#', '#'],
        ['#', '#', '#'],
        ['#', '#', '#']]

turn = 1

def printGrid():
    for i in range(3):
        for j in range(3):
            print(grid[i][j], end='')
        print()

def playTurn():
    a = map(int, input().split())
    b = list(a)

    if grid[b[1]-1][b[0]-1] == '#':
        if turn % 2 != 0:
            grid[b[1]-1][b[0]-1] = 'X'
        else:
            grid[b[1]-1][b[0]-1] = 'O'
    else:
        print('this cell is taken! try again!')
        playTurn()

def checkForWin():
    for i in grid:
       if i[0] == i[1] == i[2] and i[0] != '#':
            return i[0]

    for col in range(3):
       if grid[0][col-1] == grid[1][col-1] == grid[2][col-1] and grid[0][col-1] != '#':
           return grid[0][col-1]
    
    if grid[0][0] == grid[1][1] == grid[2][2] and grid[0][0] != '#':
        return grid[0][0]
    if grid[0][2] == grid[1][1] == grid[2][0] and grid[0][2] != '#':
        return grid[0][2]
    
    for row in grid:
        if '#' in row:  # Game is still in progress
            return None

    return 'Draw'

print(checkForWin())

while gameover == False:
    if turn == 1:
        print('')
        print('Hi, and welcome to Tic Tac Toe by Paul-Allen! This game is currently 2 player only.')
        print('')
        print('To place an X or O, write the numbers of the column and row you want, separated by a space.')
        print('Like this: 2 3')
        input('Try it yourself!', )
        print('')
        print('Good job. The game starts now. Enjoy!')
        print('')
        printGrid()
        print('')
        print('Player Ones turn')
    
    playTurn()
    print('')
    printGrid()

    turn += 1

    if turn > 5:
        result = checkForWin()
        if result == 'X':
            print('Winner: ', result)
            gameover = True
        elif result == 'O':
            print('Winner: ', result)
            gameover = True
        elif result == 'Draw':
            print('it is a draw!')
            gameover = True