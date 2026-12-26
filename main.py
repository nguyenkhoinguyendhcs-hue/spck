from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox
import sys


class HomeWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/home.ui", self)

        self.GERvsGREbutton.clicked.connect(self.openhighlightsGERvsGRE)
        self.NORvsPORbutton.clicked.connect(self.openhighlightsNORvsPOR)

    def openhighlightsGERvsGRE(self):
        self.close()
        highlights_gergre_window.show()

    def openhighlightsNORvsPOR(self):
        self.close()
        highlights_norpor_window.show()

class UserItem:
    def __init__(self, username, password):
        self.username = username
        self.password = password
    def update(self, new_data: dict):
        for attribute, value in new_data.items():
            if value:
                setattr(self, attribute, value)
User1 = UserItem("admin", "123456")
User2 = UserItem("user1", "password1")
User3 = UserItem("user2", "password2")

Users = [User1, User2, User3]
User4 = UserItem("user3", "password3")
Users.append(User4)

new_data = {"username": "new_user", "password": "new_password"}
User1.update(new_data)
print(User1.username)
print(User1.password)

class LoginWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/untitled.ui", self)

        self.loginButton.clicked.connect(self.login)
        self.registerButton.clicked.connect(self.openRegister)

    def login(self):
        username = self.txtUsername.text()
        password = self.txtPassword.text()

        if username == "admin" and password == "123456":
            home_window.show()
            self.close()
        elif username == "" or password == "":
            QMessageBox.warning(self, "Login", "Please enter username and password!")
        else:
            QMessageBox.warning(self, "Login", "Invalid username or password!")

    def openRegister(self):
        self.close()
        register_window.show()


class HighlightsNORPOR(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/highlightsNORvsPOR.ui", self)

        self.homeButton.clicked.connect(self.openHome)

    def openHome(self):
        self.close()
        home_window.show()


class HighlightsGERvsGRE(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/highlightsGERvsGRE.ui", self)

        self.homeButton.clicked.connect(self.openHome)

    def openHome(self):
        self.close()
        home_window.show()

class HighlightsENGvsESP(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/highlightsENGvsESP.ui", self)

        self.homeButton.clicked.connect(self.openHome)

    def openHome(self):
        self.close()
        home_window.show()


class RegisterWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/register.ui", self)

        self.registerButton.clicked.connect(self.register)
        self.backtologinButton.clicked.connect(self.back)

    def register(self):
        username = self.txtUsername.text()
        password = self.txtPassword.text()
        confirm = self.txtConfirmPassword.text()

        if not username or not password or not confirm:
            QMessageBox.warning(self, "Register", "Please fill in all fields.")
            return

        if password != confirm:
            QMessageBox.warning(self, "Register", "Passwords do not match.")
            return

        QMessageBox.information(self, "Register", "Account created successfully!")
        self.close()
        window.show()

    def back(self):
        self.close()
        window.show()


app = QApplication(sys.argv)

window = LoginWindow()
home_window = HomeWindow()
register_window = RegisterWindow()
highlights_norpor_window = HighlightsNORPOR()
highlights_gergre_window = HighlightsGERvsGRE()

window.show()

sys.exit(app.exec())

