# Import libraries
import sqlite3  # For interacting with the SQLite database
import random   # For generating random numbers (used for user keys)
import pygame   # For GUI
from pygame_widgets.dropdown import Dropdown  # For dropdown objects
import pygame_widgets
import sys

# Initialize pygame
pygame.init()

from constants import *
from database import DB
from game import Game
from textbar import TextBar
from button import Button

class Menu:
    """
    Handles the GUI and the users interaction with the menus
    
    Attributes:
    - _database (DB): Stores the database object for managing the databse
    - _window (Surface): Stores the pygame surface for displaying the GUI
    - _object (list): Stores a list of all the objects currently on the GUI
    - _clickedObject: Stores the last clicked object
    - _textBars (list): Contains all of the text bars to be displayed on the GUI
    - _menuButtons (list): Contains all of the buttons to be displayed on the menu
    - _homeButtons (list): Contains all of the buttons to be displayed on the home page
    """
    
    def __init__(self, database):
        self._database = database
        self._objects = []
        self._clickedObject = None
        self._textBars = [(300, 230, 500, 50, "Username"), (300, 290, 500, 50, "Password")]
        self._menuButtons = [(490, 355, 100, 50, "Enter", RED)]
        self._homeButtons = [(160, 175, 275, 50, "New Game", RED),
                             (160, 250, 275, 50, "Load Game Slot 1", WHITE),
                             (160, 305, 275, 50, "Load Game Slot 2", WHITE),
                             (160, 360, 275, 50, "Load Game Slot 3", WHITE),
                             (100, 50, 100, 50, "Sign Out", RED)]
        self._initialisePygame() # Initialise the pygame window
        userHash = self._menuLoop() # Get the user to sign in
        self._homeLoop(userHash) # Run the home page

    # Set up the pygame window, displaying all of the objects of the sign in page
    def _initialisePygame(self):
        pygame.init()
        self._window = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Othello")
        self._window.fill(GREY)
        for textBar in self._textBars:
            textBarObject = TextBar(textBar[0], textBar[1], textBar[2], textBar[3], textBar[4])
            textBarObject.draw(self._window)
            self._objects.append(textBarObject)
        for button in self._menuButtons:
            buttonObject = Button(button[0], button[1], button[2], button[3], button[4],
                                  button[5])
            buttonObject.draw(self._window)
            self._objects.append(buttonObject)
        textSurface = massiveFont.render("OTHELLO", True, BLACK)
        self._window.blit(textSurface, (140, 50))
        pygame.display.flip()
        
    # The main loop for handling the user's signing in
    def _menuLoop(self):
        self._initialisePygame()
        finished = False
        attemptSignIn = False
        while not finished:
            for event in pygame.event.get():
                # If the user closes the window
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                    finished = True
                # If the user clicks the window, get the object which was clicked and handle any operations that need to be made
                if event.type == pygame.MOUSEBUTTONUP:
                    position = pygame.mouse.get_pos()
                    clickedObjects = [o for o in self._objects if o.rect.collidepoint(position)]
                    for clickedObject in clickedObjects:
                        self._clickedObject = clickedObject
                    if len(clickedObjects) == 0:
                        self._clickedObject = None
                    else:
                        _, clicked = self._clickedObject.isClicked()
                        if clicked:
                            finished, userHash = self._signInProcess()
                            if not finished:
                                self._initialisePygame()
                # If a key is clicked, handle any changes that need to be made
                if event.type == pygame.KEYDOWN and self._clickedObject != None:
                    self._clickedObject.keyClicked(event.key, event.unicode, self._window)
        return userHash
        
    # Initialise the homme page with any objects that need to be drawn
    def _initialiseHomePage(self, userHash):
        userDetails = self._database.getUserDetails(userHash) # Get the details of the user
        self._objects = []
        self._window.fill(GREY)
        textSurface = massiveFont.render(f"{userDetails[0][1]}", True, BLACK)
        self._window.blit(textSurface, textSurface.get_rect(center=(WIDTH / 2, 70)))
        # Draw each button on the board
        for button in self._homeButtons:
            buttonObject = Button(button[0], button[1], button[2], button[3], button[4], button[5])
            buttonObject.draw(self._window)
            self._objects.append(buttonObject)
        # Get the highest and average leaderboards
        highestLeaderboard = self._database.getHighestLeaderboard()
        averageLeaderboard = self._database.getAverageLeaderboard()
        rectangle = pygame.Rect(310, 145, 130, 240)
        pygame.draw.rect(self._window, WHITE, rectangle)
        pygame.draw.rect(self._window, BLACK, rectangle, 2)
        rectangle = pygame.Rect(460, 145, 130, 240)
        pygame.draw.rect(self._window, WHITE, rectangle)
        pygame.draw.rect(self._window, BLACK, rectangle, 2)
        # Display the titles of the leaderboards
        textSurface = smallFont.render("Highest Scores", True, BLACK)
        self._window.blit(textSurface, textSurface.get_rect(center=(375, 160)))
        textSurface = smallFont.render("Average Scores", True, BLACK)
        self._window.blit(textSurface, textSurface.get_rect(center=(525, 160)))
        height = 190
        # Draw each position on the leaderboards
        for position in highestLeaderboard:
            name = position[0]
            points = position[1]
            highestLeaderboardString = str(name) + "  " + str(points)
            textSurface = smallFont.render(highestLeaderboardString, True, BLACK)
            self._window.blit(textSurface, textSurface.get_rect(center=(375, height)))
            height += 25
        height = 190
        for position in averageLeaderboard:
            averageLeaderboardString = position[0] + "  " + str(round(position[1]))
            textSurface = smallFont.render(averageLeaderboardString, True, BLACK)
            self._window.blit(textSurface, textSurface.get_rect(center=(525, height)))
            height += 25
        pygame.display.flip()
        
    # The main loop for getting any user interactions with the home page
    def _homeLoop(self, userHash):
        self._initialiseHomePage(userHash)
        finished = False
        while not finished:
            for event in pygame.event.get():
                # End the program is the user closes the window
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                    finished = True
                if event.type == pygame.MOUSEBUTTONUP:
                    position = pygame.mouse.get_pos()
                    clickedObjects = [o for o in self._objects if o.rect.collidepoint(position)]
                    for clickedObject in clickedObjects:
                        self._clickedObject = clickedObject
                    if len(clickedObjects) == 0:
                        self._clickedObject = None
                    else:
                        buttonClicked, clicked = self._clickedObject.isClicked()
                        searchDepth = _newGame = game = player1 = player2 = "None"
                        if clicked: # If a button is clicked, handle the operations that need to be made
                            # If the button is one of the load game buttons, load the chosen game
                            if buttonClicked == "Load Game Slot 1":
                                searchDepth, _newGame, game, player1, player2 = self._loadGame(
                                    userHash, 1)
                            elif buttonClicked == "Load Game Slot 2":
                                searchDepth, _newGame, game, player1, player2 = self._loadGame(
                                    userHash, 2)
                            elif buttonClicked == "Load Game Slot 3":
                                searchDepth, _newGame, game, player1, player2 = self._loadGame(
                                    userHash, 3)
                            # If the button is the New Game button, create a new game
                            elif buttonClicked == "New Game":
                                searchDepth, _newGame, game, player1, player2 = self._newGame(
                                    userHash)
                                game = True
                            # If the button is the Sign Out button, go back to the sign in page
                            elif buttonClicked == "Sign Out":
                                finished = True
                            else:
                                pass
                                
                            # Pass if no relevant actions need to be made
                            if game == "None":
                                pass
                            else:
                                currentGame = Game(self._database, self._window, searchDepth,
                                                   _newGame, game, player1, player2)
                                searchDepth = _newGame = game = player1 = player2 = False
                            self._initialiseHomePage(userHash)
                            pygame.display.flip()
       
    # The menu for getting the details of a new game from the user
    def __newGameMenu(self, userHash):
        self._objects = []
        self._window.fill(GREY)
        # Create dropdowns to get the information from the user
        dropdownPlayerNo = Dropdown(self._window, 0, 10, 200, 75, name="Select Player No",
                                    choices=["Player 1", "Player 2"], values=[0, 1],
                                    font=mediumFont, borderColour=BLACK, borderRadius=20,
                                    colour=RED)
        dropdownSecondPlayer = Dropdown(self._window, 200, 10, 200, 75, name="Second Player",
                                        choices=["New Player", "Computer"], values=[0, 1],
                                        font=mediumFont, borderColour=BLACK, borderRadius=20,
                                        colour=RED)
        dropdownDifficulty = Dropdown(self._window, 400, 10, 200, 75, name="Difficulty",
                                      choices=["Easy", "Medium", "Hard", "Impossible"],
                                      values=[1, 3, 4, 5], font=mediumFont, borderColour=BLACK,
                                      borderRadius=20, colour=RED)
        # Get the suggested difficulty from the user and display it to the user
        suggestedDifficulty = self._database.getSuggestedDifficulty(userHash)
        textSurface = largeFont.render(f"Suggested difficulty: {suggestedDifficulty}", True, BLACK)
        self._window.blit(textSurface, textSurface.get_rect(center=(300, 275)))
        rectangle = pygame.Rect(400, 10, 200, 75)
        pygame.draw.rect(self._window, GREY, rectangle)
        button = Button(WIDTH / 2, 350, 100, 50, "Confirm", RED)
        button.draw(self._window)
        pygame.display.flip()
        finished = False
        # Loop for handling user interactions with the menu
        while not finished:
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    pygame.quit()
                    finished = True
                if event.type == pygame.MOUSEBUTTONUP:
                    position = pygame.mouse.get_pos()
                    if button.rect.collidepoint(position):
                        _, confirmed = button.isClicked()
                        if confirmed:
                            dropdownPlayerNo.hide()
                            dropdownSecondPlayer.hide()
                            dropdownDifficulty.hide()
                            if dropdownSecondPlayer.getSelected() == 0:
                                
                                return dropdownPlayerNo.getSelected(), dropdownSecondPlayer.getSelected(), 1
                            else:
                                return dropdownPlayerNo.getSelected(), dropdownSecondPlayer.getSelected(), dropdownDifficulty.getSelected()
            self._window.fill(GREY)
            pygame_widgets.update(events)
            button.draw(self._window)
            if dropdownSecondPlayer.getSelected() == 0:
                rectangle = pygame.Rect(400, 10, 200, 75)
                pygame.draw.rect(self._window, GREY, rectangle)
                rectangle = pygame.Rect(300, 200, 200, 75)
                pygame.draw.rect(self._window, GREY, rectangle)
            textSurface = largeFont.render(f"Suggested difficulty: {suggestedDifficulty}", True,
                                           BLACK)
            self._window.blit(textSurface, textSurface.get_rect(center=(300, 275)))
            pygame.display.flip()
       
    # Get the details of a new game based on the new game menu
    def _newGame(self, userHash):
        playerNo, secondUser, searchDepth = self.__newGameMenu(userHash)
        players = [0, 0]
        players[playerNo] = userHash
        if secondUser == 0:
            self._initialisePygame()
            secondUser = self._menuLoop()
        else:
            secondUser = 0
        players[1 if playerNo == 0 else 0] = secondUser
        return searchDepth, True, None, players[0], players[1]
              
    # Get the game to load is the user chooses to do so
    def _getSelectedGameToLoad(self, games, selectedGame):
        # If there is no game saved in the slot, display this information to the user
        if games[selectedGame - 1] == 0:
            rectangle = pygame.Rect(WIDTH / 2 - 200, HEIGHT / 2 - 50, 400, 100)
            pygame.draw.rect(self._window, RED, rectangle)
            pygame.draw.rect(self._window, BLACK, rectangle, 2)
            textSurface = largeFont.render(f"No game saved in slot {selectedGame}", True, BLACK)
            self._window.blit(textSurface, textSurface.get_rect(center=(WIDTH / 2, HEIGHT / 2)))
            pygame.display.flip()
            pygame.time.delay(3000)
            return "Pass"
        return selectedGame - 1            
        
    # Get the id of the selected game  
    def _loadGame(self, userHash, gameToLoad):
        userDetails = self._database.getUserDetails(userHash)
        savedGames = []
        for i in [3, 4, 5]:
            savedGames.append(userDetails[0][i])
        selectedGame = self._getSelectedGameToLoad(savedGames, gameToLoad)
        if selectedGame != "Pass":
            games = ["SavedGame1", "SavedGame2", "SavedGame3"]
            selectedGameWorded = games[selectedGame]
            connection = sqlite3.connect("othello.db")
            cursor = connection.cursor()
            cursor.execute(f"""
                SELECT {selectedGameWorded} FROM USER_DETAILS
                    WHERE UserID = {userDetails[0][0]};
                """)
            output = cursor.fetchall()
            game = output[0][0]
            cursor.execute(f"""
                SELECT User1ID, User2ID FROM GAME
                    WHERE GameID = {game}
                """)
            output = cursor.fetchall()
            connection.commit()
            connection.close()
            users = list(output[0])
            users.remove(userHash)
            # If the second user is not a computer, stay of the sign in page until the correct user signs in
            if users[0] != 0:
                secondUser = 0
                while users[0] != secondUser:
                    secondUser = self._menuLoop()
        else:
            game = "None"
        return None, False, game, 0, 0
        
    # Sign in to a loaded game, stay on the page until the correct user has signed in
    def _signInLoadedGame(self, user):
        signInSuccess = False
        while not signInSuccess:
            signInSuccess, userHash = self._signInPage()
            if userHash != user:
                signInSuccess = False
        return userHash    
        
    def _signInProcess(self):
        signInSuccess = False
        # Stay on sign in page until user has successfully signed in
        signInSuccess, userHash = self._signInPage()
        return signInSuccess, userHash
    
    # Set up the sign in page with relevant objects
    def _signInPage(self):
        for obj in self._objects:
            if obj.getText() == "Username":
                username = obj.getUserText()
            elif obj.getText() == "Password":
                password = obj.getUserText()
        userAlreadyExists, hashedUsername = self._database.getHash(username)
        userDetails = self._database.getUserDetails(hashedUsername)
        if not userAlreadyExists: # If the user doesn't already exist
            # Create a file to write the user-specific key to
            with open(f"{username}Key.txt", "w") as keyFile:
                # Generate a random key of length 5
                keyFile.write("".join([chr(random.randint(65, 90)) for i in range(5)]))
            # Add the user to the database
            self._database.insertUser(hashedUsername, username, self._database.vernam(username,
                                                                                      password))
            return True, hashedUsername
        else: # If the user already exists
            # Check if the password entered is the same as the decrypted password in the database
            if password == self._database.vernam(username, userDetails[0][2]):
                return True, hashedUsername

            else:
                return False, None