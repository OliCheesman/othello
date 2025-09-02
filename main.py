# import relevant libraries
from database import DB
from menu import Menu
    
# Set up the database
database = DB()
# Keep running the menu. The program is ended when the user closes the pygame window
while True:      
    menu = Menu(database)