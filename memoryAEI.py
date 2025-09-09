from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QGridLayout, QMessageBox
from PyQt6.QtGui import QIcon
from PyQt6.QtCore import QTimer
import random
import sys

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.bestTime = self.loadBestTime()
        self.leastErrors = self.loadLeastErrors()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("MemoryAEI")
        self.setGeometry(100, 100, 450, 400)  # x, y, width, height
        self.setFixedSize(450, 400)

        self.gridLayout = QGridLayout()
        self.setLayout(self.gridLayout)

        self.pictures = []
        self.loadPictures()

        self.lblBestTime = QLabel(f"Najlepszy czas: {self.bestTime:.1f} s", self)
        self.gridLayout.addWidget(self.lblBestTime, 5, 3, 1, 4)

        self.lblLeastErrors = QLabel(f"Najmniej błędów: {self.leastErrors}", self)
        self.gridLayout.addWidget(self.lblLeastErrors, 5, 0, 1, 4)

        self.lblStatus = QLabel("Błędy: 0", self)
        self.gridLayout.addWidget(self.lblStatus, 4, 0, 1, 4)

        self.lblTimeLeft = QLabel("Czas: 0.0", self)
        self.gridLayout.addWidget(self.lblTimeLeft, 4, 3, 1, 4)

        self.btnRestart = QPushButton("Restart", self)
        self.btnRestart.clicked.connect(self.restartGame)
        self.gridLayout.addWidget(self.btnRestart, 6, 0, 1, 4)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.updateTimer)
        self.time = 0

        self.firstChoice = None
        self.secondChoice = None
        self.tries = 0

        self.restartGame()

    def loadBestTime(self):
        try:
            with open("best_time.txt", "r") as file:
                return float(file.read())
        except (FileNotFoundError, ValueError):
            return float('inf')

    def saveBestTime(self, time):
        with open("best_time.txt", "w") as file:
            file.write(str(time))

    def loadLeastErrors(self):
        try:
            with open("least_errors.txt", "r") as file:
                return int(file.read())
        except (FileNotFoundError, ValueError):
            return float('inf')

    def saveLeastErrors(self, errors):
        with open("least_errors.txt", "w") as file:
            file.write(str(errors))

    def loadPictures(self):
        self.numbers = [i//2+1 for i in range(12)]
        random.shuffle(self.numbers)

        for i in range(12):
            btn = QPushButton(self)
            btn.setFixedSize(100, 100)

            btn.setIconSize(btn.size())

            btn.clicked.connect(self.pictureClicked)
            self.gridLayout.addWidget(btn, i // 4, i % 4)
            self.pictures.append(btn)

    def pictureClicked(self):
        if self.firstChoice is None:
            self.firstChoice = self.sender()
            picNum = self.numbers[self.pictures.index(self.firstChoice)]
            self.firstChoice.setIcon(QIcon(f"pics/{picNum}.png"))
        elif self.secondChoice is None and self.sender() != self.firstChoice:
            self.secondChoice = self.sender()
            picNum = self.numbers[self.pictures.index(self.secondChoice)]
            self.secondChoice.setIcon(QIcon(f"pics/{picNum}.png"))
            QTimer.singleShot(500, self.checkPictures)

    def checkPictures(self):
        if self.numbers[self.pictures.index(self.firstChoice)] == self.numbers[self.pictures.index(self.secondChoice)]:
            self.firstChoice.setEnabled(False)
            self.secondChoice.setEnabled(False)
        else:
            self.firstChoice.setIcon(QIcon())
            self.secondChoice.setIcon(QIcon())
            self.tries += 1
            self.lblStatus.setText(f"Błędy: {self.tries}")

        self.firstChoice = None
        self.secondChoice = None

        if all(not btn.isEnabled() for btn in self.pictures):
            self.gameOver()

    def restartGame(self):
        self.time = 0
        self.tries = 0
        self.lblStatus.setText("Błędy: 0")
        self.lblTimeLeft.setText("Czas: 0.0")
        self.timer.start(100)

        random.shuffle(self.numbers)
        for btn in self.pictures:
            btn.setEnabled(True)
            btn.setIcon(QIcon())

    def updateTimer(self):
        self.time += 0.1
        self.lblTimeLeft.setText(f"Czas: {self.time:.1f}")

    def gameOver(self):
        self.timer.stop()
        newRecord = False

        if self.time < self.bestTime:
            self.bestTime = self.time
            self.saveBestTime(self.time)
            self.lblBestTime.setText(f"Najlepszy czas: {self.bestTime:.1f} s")
            newRecord = True

        if self.tries < self.leastErrors:
            self.leastErrors = self.tries
            self.saveLeastErrors(self.tries)
            self.lblLeastErrors.setText(f"Najmniej błędów: {self.leastErrors}")
            newRecord = True

        if newRecord:
            QMessageBox.information(self, "Nowy Rekord", f"Nowy rekord! Czas: {self.time:.1f} s, Błędy: {self.tries}")
        else:
            QMessageBox.information(self, "Zakończono", f"Udało się! Twój czas: {self.time:.1f} s, Błędy: {self.tries}")


app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())
