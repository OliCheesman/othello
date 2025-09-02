import os
import sqlite3


# Class which manages the database
class DB:
    def __init__(self):
        # Check if the user wants to reset the database or use the last saved version
        reset = input("Reset db? Yes[Y] No[N] ")
        if reset == "Y":
            self._resetDB()
        else:
            self._createDatabase()

    # Create the database
    def _createDatabase(self):
        connection = sqlite3.connect("othello.db")
        cursor = connection.cursor()
        
        # User_Details table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS USER_DETAILS (
                UserID INT PRIMARY KEY,
                Username VARCHAR(3),
                Password VARCHAR(20),
                SavedGame1 INT,
                SavedGame2 INT,
                SavedGame3 INT
            );
        """)
        
        # Game table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS GAME (
                GameID INTEGER PRIMARY KEY AUTOINCREMENT,
                CurrentGameStateID INT,
                GameFinished INT,
                User1ID INT,
                User2ID INT,
                SearchDepth INT,
                Player1Undos INT,
                Player2Undos INT,
                CurrentPlayer INT
            );
        """)

        # Score table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS SCORE (
                UserID INT,
                GameID INT,
                Score INT
            );
        """)


        # Game State table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS GAME_STATE (
                GameStateID INTEGER PRIMARY KEY,
                GameID INT,
                PreviousStateID INT,
                BoardRepresentation TEXT
            );
        """)  
        connection.commit()
        connection.close()
        return 0

    # Reset the database
    def _resetDB(self):
        # Delete saved database
        try:
            os.remove("othello.db")
        except FileNotFoundError:
            pass
        # Create the new database
        self._createDatabase()
        connection = sqlite3.connect("othello.db")
        cursor = connection.cursor()
        # Insert the default data with indexes into database
        for i in range(1, 51):
            cursor.execute(f"""
            INSERT INTO USER_DETAILS
                VALUES ({i}, "", "", 0, 0, 0);
        """)
        connection.commit()
        connection.close()
        return 0
    
    # Insert a new user into the table
    def insertUser(self, userID, username, password):
        connection = sqlite3.connect("othello.db")
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE USER_DETAILS
                SET Username = ?,
                    Password = ?
                WHERE UserID = ?;
        """, (username, password, userID))
        connection.commit()
        connection.close()
        printTable("USER_DETAILS")
        return 0
        
    # Retrieve the data stored at a specified index
    def getUserDetails(self, hashedUsername):
        connection = sqlite3.connect("othello.db")
        cursor = connection.cursor()
        cursor.execute(f"""
            SELECT * FROM USER_DETAILS
                WHERE UserID = {hashedUsername};
        """)
        output = cursor.fetchall()
        connection.commit()
        connection.close()
        return output
    
    def _checkForHashCollisions(self, key, hash_):
        userAlreadyExists = False
        dataAtHash = self.getUserDetails(hash_)
        usernameAtHash = dataAtHash[0][1]
        if usernameAtHash != "":
            if dataAtHash[0][1] != key:
                _, hash_ = self._checkForHashCollisions(key, hash_ + 1)
            else:
                userAlreadyExists = True
        return userAlreadyExists, hash_
        
    def getHash(self, key):
        foldedKey = 0
        for char in key:
            foldedKey += int(hex(ord(char)), 16)
        hash_ = foldedKey % 51
        userAlreadyExists, uncollisionedHash = self._checkForHashCollisions(key, hash_)
        return userAlreadyExists, uncollisionedHash
    
    def vernam(self, username, password):
        with open(f"{username}Key.txt", "r") as keyFile:
            key = keyFile.read()
        output = ""
        for i in range(len(password)):
            key_i = i % len(key)
            output += chr(ord(password[i]) ^ ord(key[key_i]))
        return output
    
    def getHighestLeaderboard(self):
        connection = sqlite3.connect("othello.db")
        cursor = connection.cursor()
        cursor.execute(f"""
            SELECT USER_DETAILS.Username, SCORE.Score
            FROM USER_DETAILS, SCORE, GAME
            WHERE USER_DETAILS.UserID = SCORE.UserID
            AND SCORE.GameID = GAME.GameID
            AND GAME.GameFinished = 1
            AND (GAME.User1ID = 0 OR GAME.User2ID = 0)
            ORDER BY SCORE.Score DESC
            LIMIT 8;
        """)
        table = cursor.fetchall()
        return table
    
    def getAverageLeaderboard(self):
        connection = sqlite3.connect("othello.db")
        cursor = connection.cursor()
        cursor.execute("""
            SELECT USER_DETAILS.Username, round(avg(SCORE.Score)) AS AverageScore
            FROM USER_DETAILS, SCORE, GAME
            WHERE USER_DETAILS.UserID = SCORE.UserID
            AND SCORE.GameID = GAME.GameID
            AND GAME.GameFinished = 1
            AND (GAME.User1ID = 0 OR GAME.User2ID = 0)
            GROUP BY USER_DETAILS.Username
            ORDER BY AverageScore DESC
            LIMIT 8;
        """)
        table = cursor.fetchall()
        return table
    
    def _getPlayersAverageScore(self, userID):
        connection = sqlite3.connect("othello.db")
        cursor = connection.cursor()
        try:
            cursor.execute(f"""
                SELECT round(avg(SCORE.Score))
                FROM USER_DETAILS, SCORE, GAME
                WHERE USER_DETAILS.UserID = SCORE.UserID
                AND SCORE.GameID = GAME.GameID
                AND GAME.GameFinished = 1
                AND (GAME.User1ID = 0 OR GAME.User2ID = 0)
                AND USER_DETAILS.UserID = {userID};
            """)
            table = cursor.fetchall()
            return table
        except:
            return []
    
    def getMultiplier(self, userHash):
        rating = self.getSuggestedDifficulty(userHash)
        if rating == "Easy":
            return 1
        elif rating == "Medium":
            return 3
        elif rating == "Hard":
            return 4
        else:
            return 5
    
    def getSuggestedDifficulty(self, userHash):
        averageScore = self._getPlayersAverageScore(userHash)
        if len(averageScore) == 0 or averageScore[0][0] == None or averageScore[0][0] < 33:
            return "Easy"
        elif averageScore[0][0] < 65:
            return "Medium"
        elif averageScore[0][0] < 97:
            return "Hard"
        else:
            return "Impossible"
        
def printTable(table):
    connection = sqlite3.connect("othello.db")
    cursor = connection.cursor()
    cursor.execute(f"SELECT * FROM {table}")
    output = cursor.fetchall()
    for row in output:
        print(row)
