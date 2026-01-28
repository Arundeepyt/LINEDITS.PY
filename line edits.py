import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLineEdit,QPushButton


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700,300,200,100)
        self.lineEdit = QLineEdit(self)
        self.button = QPushButton("Submit",self)
        self.initUi()

    def initUi(self):
        self.lineEdit.setGeometry(10, 10, 180, 20)
        self.button.setGeometry(210, 10, 180, 20)
        self.lineEdit.setStyleSheet("font-size:20px;"
                                    "font-family:Verdana;")
        self.button.setStyleSheet("font-size:20px;"
                                    "font-family:Verdana;")

        self.lineEdit.setPlaceholderText("Enter a text")

        self.button.clicked.connect(self.submit)

    def submit(self):
        text = self.lineEdit.text()
        print(f"hell0{text}")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())