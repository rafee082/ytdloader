import sys
from PyQt6.QtWidgets import QMainWindow,QApplication,QLabel
from PyQt6.QtCore import Qt,QEvent,QPointF
from PyQt6.QtGui import QCloseEvent
from PyQt6.QtGui import QMouseEvent,QPointingDevice

app=QApplication(sys.argv)
window=QMainWindow()
class event(QLabel):
    def __init__(self,text,window):
        super().__init__(text,window)
        # self.evt=evt
    def evt(self):
        print('Hello')
    def mousePressEvent(self,evt):
        print('Done')
        print(evt)

        # label.show()
# label=QLabel('label',window)
def hel():
    print('Hello')
# press=QMouseEvent(MouseButtonPress,'RightButton','NoModifier','AllPointerTypes')
# press=QMouseEvent('MouseButtonPress','RightButton','NoModifier','AllPointerTypes')
# events=QEvent()
print(dir(QMouseEvent))
print(dir(QEvent))
label=event('label',window)
# print(label.mousePressEvent(hel))
# label.mousePressEvent(hel)
label.setStyleSheet('''
                    QLabel{border:3px solid black}
                    QLabel:hover{border-color:blue}
                    ''')
label.setCursor(Qt.CursorShape.PointingHandCursor)
label.setGeometry(200,100,100,50)
# label.mousePressEvent()
print(help(QLabel.mousePressEvent))
window.resize(600,300)
# click
# print(dir(QLabel))
label.show()
window.show()
# app.exit()
# print(label.showEvent(label))
print(app.exit())
print(app.closingDown())
sys.exit(app.exec())