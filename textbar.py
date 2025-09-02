import pygame 
from constants import *

pygame.init()

class TextBar:
    """
    A class representing an interactive text input field (TextBar) in pygame.

    Attributes:
    - _x (int): X-coordinate of the text bar.
    - _y (int): Y-coordinate of the text bar.
    - _text (str): Placeholder text displayed when no input is entered.
    - _userText (str): Stores the text input by the user.
    - _width (int): Width of the text bar.
    - _height (int): Height of the text bar.
    - rect (pygame.Rect): Rectangle representing the text bar's position and size.
    """

    def __init__(self, x, y, width, height, text):
        self._x = x
        self._y = y
        self._text = text
        self._userText = ""  # User input text starts empty
        self._height = height
        self._width = width    
        # Create a rectangle centered at (x, y) with given width and height
        self.rect = pygame.Rect(x - self._width // 2, y - self._height // 2, self._width, self._height)

    def draw(self, window):
        """
        Draws the text bar on the given pygame window.
        
        - Draws a white box
        - Draws a black border
        - Renders the text
        """
        pygame.draw.rect(window, WHITE, self.rect)  # Draw text bar background
        pygame.draw.rect(window, BLACK, self.rect, 2)  # Draw border
        text, textColour = self._displayText()  # Get the appropriate text and color based on if the user has inputted some text
        textSurface = mediumFont.render(text, True, textColour)
        window.blit(textSurface, (self._x - self._width // 2.1, self._y - self._height // 2.5))  # Display text

    def _displayText(self):
        """
        Determines the text and color to display in the text bar.

        - If the user has not entered text, returns the placeholder text in grey.
        - Otherwise, returns the user's text in black.
        """
        if self._userText == "":
            return self._text, (224, 224, 224)  # Display placeholder text in light grey
        else:
            return self._userText, BLACK  # Display user-entered text in black

    def keyClicked(self, key, character, window):
        """
        Handles keyboard input for the text bar.

        - If the user presses backspace, it removes the last character.
        - Otherwise, it appends the typed character to the input text.
        - Redraws the text bar after each key press.
        """
        if key == pygame.K_BACKSPACE:  # If backspace is pressed, remove last character
            self._userText = self._userText[:-1]
        else:
            if str(character) in ALLOWED_CHARACTERS:
                self._userText += str(character)  # Append character to user input
        self.draw(window)  # Redraw the text bar with updated text
        pygame.display.flip()

    def isClicked(self):
        """
        Returns the text label of the text bar and a default False value.
        """
        return self._text, False

    def getText(self):
        """
        Retrieves the placeholder text of the text bar.
        """
        return self._text

    def getUserText(self):
        """
        Retrieves the user-entered text from the text bar.
        """
        return self._userText
