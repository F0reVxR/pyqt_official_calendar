import datetime
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QRadioButton, QTextEdit, QWidget, QVBoxLayout, QHBoxLayout,
                             QLineEdit, QPushButton, QListWidget, QListWidgetItem,
                             QProgressBar, QLabel, QMessageBox, QGridLayout, QAbstractButton)
import pandas as pd
import os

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