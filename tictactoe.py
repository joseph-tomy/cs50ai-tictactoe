"""
Tic Tac Toe Player
"""

import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    xc =0
    yc = 0
    for row in board:
        for element in row:
            if element == X:
                xc+=1
            elif element == O :
                yc+=1
    if yc == xc :
        return "X"
    else :
        return "O"      


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    s = set()
    for i, row in enumerate(board):
       for j ,element in enumerate(row):
           if element == EMPTY:
               s.add((i,j))
    return s
def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    
    nb = [row.copy() for row in board]
    i = action[0]
    j = action[1]
    if board[i][j] != EMPTY:
        raise Exception("not valid")
    
    z = player(board)
    nb[i][j] = z
    return nb


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    for row in board  :
        if row[0]is not None and row[0]==row[1]==row[2]  :
            return row[0]
    for i in range(3):
        if board [0][i] is not None and board [0][i] == board[1][i] == board[2][i]  :
            return board[0][i]
    if board[0][0] is not None and board[0][0] == board[1][1] == board[2][2] is not None :
        return board[0][0]
    if board[0][2] is not None and board[0][2] == board[1][1] == board[2][0] is not None :
        return board[0][2]
    return None
    

def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) is not None :
        return True
    for row in board :
        for element in row :
            if element == EMPTY :
                return False
    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    w = winner(board)
    if w == "X" :
        return 1
    elif w == "O" :
        return -1
    else :
        return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    

    if terminal(board):
        return None

    if player(board) == X:

        best_value = -math.inf
        best_action = None

        for action in actions(board):

            value = min_value(result(board, action))

            if value > best_value:
                best_value = value
                best_action = action

        return best_action

    else:

        best_value = math.inf
        best_action = None

        for action in actions(board):

            value = max_value(result(board, action))

            if value < best_value:
                best_value = value
                best_action = action

        return best_action
def max_value(board):
    if terminal(board):
        return utility(board)
    
    n = -math.inf
    for action in actions(board):

            value = min_value(result(board, action))

            if n < value:
                n = value
    return n         
def min_value(board):
    if terminal(board):
        return utility(board)
    
    n = math.inf
    for action in actions(board):

            value = max_value(result(board, action))

            if n > value:
                n = value
    return n 
   