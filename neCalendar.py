import sys
import calendar
import datetime
from PyQt6.QtWidgets import (QApplication, QButtonGroup, QWidget, QLineEdit, QPushButton, QListWidget, QLabel, QGridLayout)
from funcForApp import Functions

func = Functions()
app = QApplication(sys.argv)
root = QWidget()
grid = QGridLayout()
listWidget = QListWidget()
lineEdit = QLineEdit()
pushButton = QPushButton()
labelMonthYear = QLabel()
leftButton, rightButton = QPushButton(), QPushButton()

now = datetime.date.today()
todayMonth = now.month
todayYear = now.year
todayDay = now.day
state = (todayMonth, todayYear)

MONTHS = ['Декабрь', 'Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь', 'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь']

def changeMonthsYears(delta:int):
    global todayMonth, todayYear
    todayMonth += delta
    if todayMonth == 0:
        todayMonth = 12
        todayYear -= 1
    if todayMonth == 13:
        todayMonth = 1
        todayYear += 1
    return f'{MONTHS[todayMonth%12]}, {todayYear}'

labelList = ['ПН', 'ВТ', 'СР', 'ЧТ', 'ПТ', 'СБ', 'ВС']
buttonGroup = QButtonGroup(root)
listButtons = []

def rebuildGrid():
    for b in listButtons:
        buttonGroup.removeButton(b)
        grid.removeWidget(b)
        b.deleteLater()
    listButtons.clear()
    listWidget.clear()
    firstWeekday = datetime.date(todayYear, todayMonth, 1).weekday()
    febDays = 29 if calendar.isleap(todayYear) else 28
    monthDict = {
        0: 31, 1: 31, 2: febDays, 3: 31, 4: 30, 5: 31,
        6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31
    }
    startMonth = [i for i in range(monthDict.get(todayMonth - 1) - firstWeekday + 1, monthDict.get(todayMonth - 1) + 1)]
    midMonth = [i for i in range(1, monthDict.get(todayMonth) + 1)]
    endMonth = [i for i in range(1, 43 - len(startMonth) - len(midMonth))]
    buttonList = startMonth + midMonth + endMonth
    
    for i in range(0, len(buttonList)):
        dateButton = QPushButton(str(buttonList[i]))
        dateButton.setCheckable(True)
        dateButton.clicked.connect(lambda: func.getInformationFromCsv(buttonGroup.checkedButton(), listWidget, labelMonthYear))
        buttonGroup.addButton(dateButton)
        if i < len(startMonth) or i >= len(startMonth) + len(midMonth):
            dateButton.setEnabled(False)
        grid.addWidget(dateButton, i // 7 + 2, i % 7)
        listButtons.append(dateButton)

def onMonthChanged(delta:int):
    labelMonthYear.setText(changeMonthsYears(delta))
    rebuildGrid()

labelMonthYear.setText(changeMonthsYears(0))

for k in range(0, len(labelList)):
    labelDate = QLabel()
    labelDate.setText(labelList[k])
    grid.addWidget(labelDate, 1, k)

rebuildGrid()

pushButton.setText('Добавить задачу')
pushButton.clicked.connect(lambda: func.saveTextAndWriteIntoListWidget(lineEdit, buttonGroup.checkedButton(), labelMonthYear))
pushButton.clicked.connect(lambda: func.getInformationFromCsv(buttonGroup.checkedButton(), listWidget, labelMonthYear))
leftButton.clicked.connect(lambda: onMonthChanged(-1))
rightButton.clicked.connect(lambda: onMonthChanged(1))

grid.addWidget(leftButton, 0, 0)
grid.addWidget(labelMonthYear, 0, 3, 1, 3)
grid.addWidget(rightButton, 0, 6)

grid.addWidget(listWidget, 8, 0, 3, 7)
grid.addWidget(lineEdit, 11, 0, 1, 5)
grid.addWidget(pushButton, 11, 5, 1, 2)
root.resize(400, 400)
root.setLayout(grid)

root.show()

sys.exit(app.exec())