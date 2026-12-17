import os
import sys
import pandas as pd
import calendar
import datetime
from PyQt6.QtCore import QUrl
from PyQt6.QtMultimedia import QSoundEffect
from PyQt6.QtWidgets import (QApplication, QButtonGroup, QWidget, 
                             QLineEdit, QPushButton, QListWidget, 
                             QLabel, QGridLayout, QAbstractButton)

QSS = """
QWidget { background: #1e1f22; color: #e6e6e6; font-size: 13px; }
QLineEdit { background: #2b2d30; border: 1px solid #3d3f43; border-radius: 6px; padding: 6px 8px; }
QLineEdit:focus { border: 1px solid #3d7ebf; }
QPushButton { background: #2b2d30; border: 1px solid #3d3f43; border-radius: 6px; padding: 6px 14px; }
QPushButton:hover { background: #34373b; }
QPushButton#primary { background: #3d7ebf; border: none; color: white; font-weight: 600; }
QListWidget { background: #26282b; alternate-background-color: #2b2d30;
              border: 1px solid #3d3f43; border-radius: 6px; padding: 4px; }
QListWidget::item { padding: 6px; }
QListWidget::item:selected { background: #3d7ebf; color: white; }
"""

class Functions:
    
    @staticmethod
    def saveTextAndWriteIntoListWidget(inputText: QLineEdit,
                                       dateButton: QAbstractButton,
                                       monthYearLabel: QLabel
                                       ):
        text = inputText.text()
        date = dateButton.text()
        month, year = monthYearLabel.text().split(', ')
        df = pd.DataFrame({'Year' : [year], 'Month' : [month], 'Date' : [date], 'Text' : [text]})
        df.to_csv('dateText.csv', index=False, mode="a", sep=",", header=not os.path.isfile("dateText.csv"))
        inputText.clear()

    @staticmethod
    def getInformationFromCsv(dateButton: QAbstractButton,
                              listWidget: QListWidget,
                              monthYearLabel: QLabel):
        listWidget.clear()
        if dateButton is None or not os.path.isfile('dateText.csv'):
            return
        month, year = monthYearLabel.text().split(', ')
        df = pd.read_csv('dateText.csv', encoding='utf-8')
        rows = df[(df['Year'] == int(year)) &
                  (df['Month'] == month) &
                  (df['Date'] == int(dateButton.text()))]
        for item in rows['Text']:
            listWidget.addItem(str(item))

class Calendariev(QWidget):

    def __init__(self):
        super().__init__()

        self.click_sound = QSoundEffect()

        base_dir = os.path.dirname(os.path.abspath("calendarClass.py"))
        sound_path = os.path.join(base_dir, "LockChime.wav")

        self.click_sound.setSource(QUrl.fromLocalFile(sound_path))
        self.click_sound.setVolume(0.8)

        self.root = QWidget()
        self.grid = QGridLayout()
        self.listWidget = QListWidget()
        self.lineEdit = QLineEdit()
        self.pushButton = QPushButton()
        self.labelMonthYear = QLabel()
        self.leftButton, self.rightButton = QPushButton(), QPushButton()

        self.pushButton.clicked.connect(self.clicked_sound)
        self.leftButton.clicked.connect(self.clicked_sound)
        self.rightButton.clicked.connect(self.clicked_sound)

        self.MONTHS = ['Декабрь', 'Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь', 'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь']
        self.LABELLIST = ['ПН', 'ВТ', 'СР', 'ЧТ', 'ПТ', 'СБ', 'ВС']

        self.buttonGroup = QButtonGroup(self.root)
        self.listButtons = []

        self.now = datetime.date.today()
        self.todayMonth = self.now.month
        self.todayYear = self.now.year
        self.todayDay = self.now.day
        self.state = (self.todayMonth, self.todayYear)

        self.buttonGroup.buttonClicked.connect(
            lambda btn: Functions.getInformationFromCsv(btn, self.listWidget, self.labelMonthYear)
        )

        self.labelsConfig()
        self.pushButtonsConfig()
        self.rebuildGrid()
        self.gridConfig()
        self.rootConfig()

    def clicked_sound(self):
        self.click_sound.play()

    def changeMonthsYears(self, delta:int):
        self.todayMonth += delta
        if self.todayMonth == 0:
            self.todayMonth = 12
            self.todayYear -= 1
        if self.todayMonth == 13:
            self.todayMonth = 1
            self.todayYear += 1
        return f'{self.MONTHS[self.todayMonth%12]}, {self.todayYear}'

    def rebuildGrid(self):
        for b in self.listButtons:
            self.buttonGroup.removeButton(b)
            self.grid.removeWidget(b)
            b.deleteLater()
        self.listButtons.clear()
        self.listWidget.clear()
        firstWeekday = datetime.date(self.todayYear, self.todayMonth, 1).weekday()
        febDays = 29 if calendar.isleap(self.todayYear) else 28
        monthDict = {
            0: 31, 1: 31, 2: febDays, 3: 31, 4: 30, 5: 31,
            6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31
        }
        startMonth = [i for i in range(monthDict.get(self.todayMonth - 1) - firstWeekday + 1, monthDict.get(self.todayMonth - 1) + 1)]
        midMonth = [i for i in range(1, monthDict.get(self.todayMonth) + 1)]
        endMonth = [i for i in range(1, 43 - len(startMonth) - len(midMonth))]
        buttonList = startMonth + midMonth + endMonth
        
        for i in range(0, len(buttonList)):
            dateButton = QPushButton(str(buttonList[i]))
            dateButton.setCheckable(True)
            dateButton.clicked.connect(self.clicked_sound)
            self.buttonGroup.addButton(dateButton)
            if i < len(startMonth) or i >= len(startMonth) + len(midMonth):
                dateButton.setEnabled(False)
            self.grid.addWidget(dateButton, i // 7 + 2, i % 7)
            self.listButtons.append(dateButton)

    def onMonthChanged(self, delta:int):
        self.labelMonthYear.setText(self.changeMonthsYears(delta))
        self.rebuildGrid()

    def labelsConfig(self):
        self.labelMonthYear.setText(self.changeMonthsYears(0))

        for k, day_name in enumerate(self.LABELLIST):
            labelDate = QLabel(day_name)
            self.grid.addWidget(labelDate, 1, k)

    def pushButtonsConfig(self):
        self.pushButton.setText('Добавить задачу')
        self.leftButton.setText('<')
        self.rightButton.setText('>')

        self.pushButton.clicked.connect(self.addTaskHandler)
        self.leftButton.clicked.connect(lambda: self.onMonthChanged(-1))
        self.rightButton.clicked.connect(lambda: self.onMonthChanged(1))

    def addTaskHandler(self):
        selected_btn = self.buttonGroup.checkedButton()
        if selected_btn is None:
            return
        Functions.saveTextAndWriteIntoListWidget(self.lineEdit, selected_btn, self.labelMonthYear)
        Functions.getInformationFromCsv(selected_btn, self.listWidget, self.labelMonthYear)

    def gridConfig(self):
        self.grid.addWidget(self.leftButton, 0, 0)
        self.grid.addWidget(self.labelMonthYear, 0, 3, 1, 3)
        self.grid.addWidget(self.rightButton, 0, 6)

        self.grid.addWidget(self.listWidget, 8, 0, 3, 7)
        self.grid.addWidget(self.lineEdit, 11, 0, 1, 5)
        self.grid.addWidget(self.pushButton, 11, 5, 1, 2)

    def rootConfig(self):
        self.resize(600, 500)
        self.setLayout(self.grid)

def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setStyleSheet(QSS)
    window = Calendariev()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()