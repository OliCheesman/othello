import pygame 
from constants import *

pygame.init()

class Toggle:
    """
    A class representing a toggle button in pygame.

    Attributes:
    - _x (int): X-coordinate of the toggle button.
    - _y (int): Y-coordinate of the toggle button.
    - _text (str): Label displayed next to the toggle.
    - _width (int): Width of the toggle button.
    - _height (int): Height of the toggle button.
    - _colour1 (tuple): RGB color when toggle is OFF.
    - _colour2 (tuple): RGB color when toggle is ON.
    - _value (bool): Current state of the toggle (True for ON, False for OFF).
    - _currentColour (tuple): The current color based on the toggle state.
    - rect (pygame.Rect): A rectangle representing the toggle button's position and size.
    - _window (pygame.Surface): Reference to the pygame window for redrawing.
    """

    def __init__(self, x, y, width, height, text, colour1, colour2, value):
        self._x = x
        self._y = y
        self._text = text
        self._height = height
        self._width = width
        self._colour1 = colour1
        self._colour2 = colour2
        self._value = value

        # Set the initial toggle color based on the value
        self._currentColour = colour2 if self._value else colour1

        # Create a rectangle centered at (x, y) with given width and height
        self.rect = pygame.Rect(x - self._width // 2, y - self._height // 2, self._width, self._height)


    def draw(self, window):
        """
        Draws the toggle button on the given pygame window.
        """
        pygame.draw.rect(window, self._currentColour, self.rect)  # Draw toggle background
        pygame.draw.rect(window, BLACK, self.rect, 2)  # Draw border
        textSurface = mediumFont.render(self._text, True, BLACK)  # Render toggle text
        window.blit(textSurface, (self._x - 70, self._y - self._height // 2.5))  # Position text next to toggle
        self._window = window  # Store window reference for redrawing


    def isClicked(self):
        """
        Handles a click event on the toggle button.

        - Switches the current toggle color.
        - Flips the toggle state (True/False).
        - Redraws the toggle on the window.
        """
        # Toggle between colors
        self._currentColour = self._colour2 if self._currentColour == self._colour1 else self._colour1
        
        # Toggle the boolean value
        self._value = not self._value

        # Redraw the toggle in its new state
        self.draw(self._window)

        return self._value


    def getText(self):
        """
        Retrieves the text associated with the toggle.
        """
        return self._text
