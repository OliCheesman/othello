from board import Board

class AIPlayer:
    """
    Handles the moves made by the computer player using the _minimax algorithm with Alpha-Beta pruning.

    Attributes:
    - _playerNumber (int): Either 1 or 2, representing black or white respectively.
    - _depth (int): The search depth for the _minimax algorithm.
    """

    def __init__(self, playerNumber, board, searchDepth):
        self._playerNumber = playerNumber
        self._depth = searchDepth

        # Decides on a move and makes it on the board
    def move(self, board):
        # Uses the _minimax algorithm to get the best move
        row, column, _ = self._minimax(board, self._getPhase(board), 0, self._playerNumber, -float("inf"), float("inf"))
        # Make the move on the board
        board.makeMove(self._playerNumber, row, column)
        return f"{column}x{row}"

        # Determines the phase of the game (1 for the opening and 2 for the endgame)
    def _getPhase(self, board):
        zeroCount = sum(row.count(0) for row in board.getBoard())
        return 2 if zeroCount <= self._depth else 1

    def _minimax(self, board, phase, depth, playerNumber, alpha, beta):
        phase = self._getPhase(board)
        
        # Base case: Reached max depth or game over
        if depth == self._depth or board.gameOver():
            return (0, 0, self._utilityOpening(board)) if phase == 1 else (0, 0, self._utilityEnd(board))

        possibleActions = board.getValidMoves(playerNumber)

        if playerNumber == 1:  # Maximizing player
            bestValue = -float("inf")
            bestRow, bestColumn = -1, -1
            for row, column in possibleActions: # Test each legal move
                boardCopy = board.makeMoveOnCopy(playerNumber, row, column) # Make move on a copy of the board
                # Call the algorithm again, getting the value of the move
                _, _, value = self._minimax(Board(False, boardCopy, board.getWindow()), phase, depth + 1, self.switchPlayer(playerNumber), alpha, beta)
                
                # If the value is better than the current best value, update the best value with the current value
                if value > bestValue:
                    bestValue, bestRow, bestColumn = value, row, column
                
                alpha = max(alpha, bestValue)
                if beta <= alpha:  # Alpha-Beta pruning
                    break
            return bestRow, bestColumn, bestValue
        
        else:  # Minimizing player
            bestValue = float("inf")
            bestRow, bestColumn = -1, -1
            for row, column in possibleActions: # Test each legal move
                boardCopy = board.makeMoveOnCopy(playerNumber, row, column) # Make move on a copy of the board
                # Call algorithm again, the value of the move
                _, _, value = self._minimax(Board(False, boardCopy, board.getWindow()), phase, depth + 1, self.switchPlayer(playerNumber), alpha, beta)
                
                # If the value is less than the best value, set the current move as the best move
                if value < bestValue:
                    bestValue, bestRow, bestColumn = value, row, column
                
                beta = min(beta, bestValue)
                if beta <= alpha:  # Alpha-Beta pruning
                    break
            return bestRow, bestColumn, bestValue

    def _utilityOpening(self, board):
        """
        Evaluates the board state during the opening/mid-game phase based on:
        - counterCount - The number of counters each player has
        - corners - The number of corners each player has
        - cornerCloseness - The number of counters each player has adjacent to an empty corner (high value considered bad)
        - mobility - The number of moves each player can make
        - frontiers - The number counters the player has which are adjacent to an empty square
        - pieceValue - Values of each position a player occupies based on set weightings
        """
        
        # A 2D list of the weights of each position on the board
        positionValues =  [
            [20, -3, 11, 8, 8, 11, -3, 20],
            [-3, -7, -4, 1, 1, -4, -7, -3],
            [11, -4, 2, 2, 2, 2, -4, 11],
            [8, 1, 2, -3, -3, 2, 1, 8],
            [8, 1, 2, -3, -3, 2, 1, 8],
            [11, -4, 2, 2, 2, 2, -4, 11],
            [-3, -7, -4, 1, 1, -4, -7, -3],
            [20, -3, 11, 8, 8, 11, -3, 20]
        ]
        
        # Used for moving in all possible directions during tests
        xDirections = [-1, -1, 0, 1, 1, 1, 0, -1]
        yDirections = [0, 1, 1, 1, 0, -1, -1, -1]

        # Initialise counting values to 0
        counters1 = 0
        counters2 = 0
        frontTiles1 = 0
        frontTiles2 = 0
        counter1Values = 0
        counter2Values = 0
        
        # Iterate through every position on the board
        for i in range(8):
            for j in range(8):
                
                # Update the weighted values of each counter for each player and the number of counters each player has
                if board._board[i][j] == 1:
                    counter1Values += positionValues[i][j]
                    counters1 += 1
                elif board._board[i][j] == 2:
                    counter2Values += positionValues[i][j]
                    counters2 += 1
                    
                # Calculates the number of blank places around players for frontiers
                if board._board[i][j] != 0:
                    for k in range(8):
                        x = i + xDirections[k]
                        y = j + yDirections[k]
                        if (x >= 0 and x < 8 and y >= 0 and y < 8 and
                                board._board[x][y] == 0):
                            if board._board[i][j] == 1:
                                frontTiles1 += 1
                            else:
                                frontTiles2 += 1
                            break
        
        # Calculates the score for the weighted values for each player
        if counter1Values > counter2Values:
            pieceDifference = (100 * abs(counter1Values)) / (abs(counter1Values) + abs(counter2Values))
        elif counter1Values < counter2Values:
            pieceDifference = -(100 * abs(counter2Values)) / (abs(counter1Values) + abs(counter2Values))
        else:
            # If the values are the same, the score is just 0 
            pieceDifference = 0
                        
        # Calcluates the score for the number of counters each player has
        if counters1 > counters2:
            counterCount = (100.0 * counters1) / (counters1 + counters2)
        elif counters1 < counters2:
            counterCount = -(100.0 * counters2) / (counters1 + counters2)
        else:
            counterCount = 0
            
        # Calculates the score for the number of frontiers each player has
        if frontTiles1 > frontTiles2:
            frontiers = -(100.0 * frontTiles1) / (frontTiles1 + frontTiles2)
        elif frontTiles1 < frontTiles2:
            frontiers = (100.0 * frontTiles2) / (frontTiles1 + frontTiles2)
        else:
            frontiers = 0
            
        # Passes through each corner, counting the number of counters each player has in corners
        counters1 = counters2 = 0
        if board._board[0][0] == 1:
            counters1 += 1
        elif board._board[0][0] == 2:
            counters2 += 1
        if board._board[0][7] == 1:
            counters1 += 1
        elif board._board[0][7] == 2:
            counters2 += 1
        if board._board[7][0] == 1:
            counters1 += 1
        elif board._board[7][0] == 2:
            counters2 += 1
        if board._board[7][7] == 1:
            counters1 += 1
        elif board._board[7][7] == 2:
            counters2 += 1
        # Calulates the final score for the corner count
        corners = 25 * (counters1 - counters2)
        
        # For each corner, if it is unclaimed, find the number of pieces each player has around the corner
        counters1 = counters2 = 0
        if board._board[0][0] == 0:
            if board._board[0][1] == 1:
                counters1 += 1
            elif board._board[0][1] == 2:
                counters2 += 1
            if board._board[1][1] == 1:
                counters1 += 1
            elif board._board[1][1] == 2:
                counters2 += 1
            if board._board[1][0] == 1:
                counters1 += 1
            elif board._board[1][0] == 2:
                counters2 += 1

        if board._board[0][7] == 0:
            if board._board[0][6] == 1:
                counters1 += 1
            elif board._board[0][6] == 2:
                counters2 += 1
            if board._board[1][6] == 1:
                counters1 += 1
            elif board._board[1][6] == 2:
                counters2 += 1
            if board._board[1][7] == 1:
                counters1 += 1
            elif board._board[1][7] == 2:
                counters2 += 1

        if board._board[7][0] == 0:
            if board._board[7][1] == 1:
                counters1 += 1
            elif board._board[7][1] == 2:
                counters2 += 1
            if board._board[6][1] == 1:
                counters1 += 1
            elif board._board[6][1] == 2:
                counters2 += 1
            if board._board[6][0] == 1:
                counters1 += 1
            elif board._board[6][0] == 2:
                counters2 += 1

        if board._board[7][7] == 0:
            if board._board[6][7] == 1:
                counters1 += 1
            elif board._board[6][7] == 2:
                counters2 += 1
            if board._board[6][6] == 1:
                counters1 += 1
            elif board._board[6][6] == 2:
                counters2 += 1
            if board._board[7][6] == 1:
                counters1 += 1
            elif board._board[7][6] == 2:
                counters2 += 1

        # Calculate the final score for the counters around the corners,
        # but use a negative weighting since having lots of spaces around corners is considered bad
        cornerCloseness = -12.5 * (counters1 - counters2)
        
        # Find the number of moves each player can make
        player1Moves = len(board.getValidMoves(1))
        player2Moves = len(board.getValidMoves(2))

        # Calculate the score for each player based on how many moves they can make
        if player1Moves > player2Moves:
            mobility = (100.0 * player1Moves) / (player1Moves + player2Moves)
        elif player1Moves < player2Moves:
            mobility = -(100.0 * player2Moves) / (player1Moves + player2Moves)
        else:
            mobility = 0

        # Return the final utility of the state using the given weightings
        return (10 * counterCount) + (800 * corners) + (380 * cornerCloseness) + (80 * mobility) + (75 * frontiers) + (10 * pieceDifference)

    def _utilityEnd(self, board):
        # Counts the pieces on the board to evaluate the endgame state
        return sum(row.count(1) - row.count(2) for row in board._board)

    def switchPlayer(self, player):
        # Switches the player number (1 -> 2, 2 -> 1)
        return 1 if player == 2 else 2

    def getID(self):
        # Returns the players ID (always 0)
        return 0

    def getName(self):
        # Returns the players name (always 0)
        return "Computer"
