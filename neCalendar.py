import sys
import calendar
import datetime
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QButtonGroup, QRadioButton, QTextEdit, QWidget, QVBoxLayout, QHBoxLayout,
                             QLineEdit, QPushButton, QListWidget, QListWidgetItem,
                             QProgressBar, QLabel, QMessageBox, QGridLayout)
from funcForApp import Functions

func = Functions()
app = QApplication(sys.argv)
root = QWidget()
grid = QGridLayout()
listWidget = QListWidget()
lineEdit = QLineEdit()
pushButton = QPushButton()

now = datetime.date.today()
todayMonth = now.month
todayYear = now.year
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

labelList = ['ПН', 'ВТ', 'СР', 'ЧТ', 'ПТ', 'СБ', 'ВС']
buttonGroup = QButtonGroup(root)

for k in range(0, len(labelList)):
    labelDate = QLabel()
    labelDate.setText(labelList[k])
    grid.addWidget(labelDate, 0, k)

listButtons = []

for i in range(0, len(buttonList)):
    dateButton = QPushButton(str(buttonList[i]))
    dateButton.setCheckable(True)
    dateButton.clicked.connect(lambda: func.getInformationFromCsv(buttonGroup.checkedButton(), listWidget))
    def check(dateButton):
        return dateButton
    buttonGroup.addButton(dateButton)
    if i < firstWeekday or i >= len(startMonth) + len(midMonth):
        dateButton.setEnabled(False)
    grid.addWidget(dateButton, i // 7 + 1, i % 7)

pushButton.setText('Добавить задачу')
pushButton.clicked.connect(lambda: func.saveTextAndWriteIntoListWidget(lineEdit, buttonGroup.checkedButton()))
pushButton.clicked.connect(lambda: func.getInformationFromCsv(buttonGroup.checkedButton(), listWidget))


grid.addWidget(listWidget, 7, 0, 3, 7)
grid.addWidget(lineEdit, 10, 0, 1, 5)
grid.addWidget(pushButton, 10, 5, 1, 2)
root.resize(400, 400)
root.setLayout(grid)

root.show()

sys.exit(app.exec())