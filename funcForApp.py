import sys
import datetime #импорт
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QRadioButton, QTextEdit, QWidget, QVBoxLayout, QHBoxLayout,
                             QLineEdit, QPushButton, QListWidget, QListWidgetItem,
                             QProgressBar, QLabel, QMessageBox, QGridLayout, QAbstractButton)
import pandas as pd
import os
import csv


class Functions:
    def saveTextAndWriteIntoListWidget(self, inputText: QLineEdit,
                                       dateButton: QAbstractButton):
        text = inputText.text()
        date = dateButton.text()
        df = pd.DataFrame({'Date' : [date], 'Text' : [text]})
        df.to_csv('dateText.csv', index=False, mode="a", sep=",", header=not os.path.isfile("dateText.csv"))

    def getInformationFromCsv(self, date: QAbstractButton, 
                              listWidget: QListWidget):
        try:
            listWidget.clear()
            df = pd.read_csv('dateText.csv', index_col='Date')
            dateText = df.loc[int(date.text())]
            allText = [dateText['Text']]
            if len(allText) > 1:
                for item in allText:
                        for i in item:
                            listWidget.addItem(i)
            if len(allText) == 1:
                listWidget.addItem(allText[0])
        except Exception as e:
            print(e)
            listWidget.clear()




    

