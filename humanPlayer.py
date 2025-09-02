from board import Board

class HumanPlayer:
    """
        A class which handles the moves made by a human player
        
        Attributes:
        - _id - Stores the individual ID of the player
        - _playerNumber - Either 1 or 2, depending on whether the player is black or white respecitvely
        - _name - Stores the username of the player
    """
    
    def __init__(self, userID, playerNumber, playerName):
        
        self._id = userID
        self._playerNumber = playerNumber
        self._name = playerName
        
        
    def move(self, board, move):
        # Makes the chosen move of the player onto the board
        column = int(move[0])
        row = int(move[2])
        board.makeMove(self._playerNumber, row, column)
        return move
    
    def getID(self):
        # Returns the player's id
        return self._id
    
    def getName(self):
        # Returns the player's username
        return self._name