# # # # # # from PyQt6.QtWidgets import QApplication,QMainWindow
# # # # # # from PyQt6.QtGui import QIcon
# # # # # # import sys

# # # # # # app=QApplication(sys.argv)
# # # # # # window=QMainWindow()
# # # # # # window.setWindowTitle('MedLoader')
# # # # # # window.setWindowIcon(QIcon('D:/YTDLP/previous-multimedia-option-svgrepo-com (2).ico'))
# # # # # # window.setStyleSheet('background-color:#8f8f8f')
# # # # # # window.resize(600,300)
# # # # # # window.show()
# # # # # # sys.exit(app.exec())

# # # # # from PyQt6.QtWidgets import QApplication,QMainWindow,QLineEdit,QComboBox,QPushButton,QInputDialog,QFileDialog
# # # # # from PyQt6.QtGui import QIcon
# # # # # from PyQt6.QtCore import Qt
# # # # # import sys

# # # # # app=QApplication(sys.argv)
# # # # # window=QMainWindow()
# # # # # window.setStyleSheet('background-color:#878787')
# # # # # window.setWindowTitle('MedLoader')
# # # # # window.resize(600,300)
# # # # # window.setWindowIcon(QIcon('D:/YTDLP/previous-multimedia-option-svgrepo-com (2).ico'))

# # # # # input_box=QLineEdit(window)
# # # # # input_box.setPlaceholderText('Enter URL here.....')
# # # # # input_box.setGeometry(50,20,400,30)
# # # # # input_box.setStyleSheet('background-color:white;color:black;border:1px solid black;border-top-left-radius:10px;border-bottom-left-radius:10px')

# # # # # button_show=QPushButton('Show',window)
# # # # # button_show.setGeometry(450,20,50,30)
# # # # # button_show.setStyleSheet('''
# # # # #                             QPushButton{background-color:white;color:black; box-sizng:border-box; border:1px solid black; border-top-right-radius:10px;border-bottom-right-radius:10px; font-weight:bold;}
# # # # #                             QPushButton:hover {border:1px solid #46E4E6; box-sizing:border-box}
# # # # #                             ''')
# # # # # button_show.setCursor(Qt.CursorShape.PointingHandCursor)
# # # # # # button_show.setStyleSheet('background-color:white;color:black; border:1px solid black; border-top-right-radius:10px;border-bottom-right-radius:10px; font-weight:bold;')
# # # # # browse_button=QPushButton('Browse',window)
# # # # # browse_button.setGeometry(450,70,50,30)
# # # # # def browse():
# # # # #     path_adress=QFileDialog.getExistingDirectory(window,'Select Folder')
# # # # #     input_box_path.setText(path_adress)
# # # # # browse_button.clicked.connect(browse)
# # # # # # button_path=QPushButton('Browse',window)
# # # # # browse_button.setStyleSheet('''
# # # # #                             QPushButton{background-color:white;color:black; box-sizng:border-box; border:1px solid black; border-top-right-radius:10px;border-bottom-right-radius:10px; font-weight:bold;}
# # # # #                             QPushButton:hover {border:1px solid #46E4E6; box-sizing:border-box}
# # # # #                             ''')
# # # # # browse_button.setCursor(Qt.CursorShape.PointingHandCursor)

# # # # # input_box_path=QLineEdit(window)
# # # # # input_box_path.setPlaceholderText('Enter path here.....')
# # # # # input_box_path.setGeometry(50,70,400,30)
# # # # # # input_box_path.setText(path_adress)
# # # # # input_box_path.setStyleSheet('background-color:white;color:black;border:1px solid black;border-top-left-radius:10px;border-bottom-left-radius:10px')

# # # # # # item,ok=QInputDialog.getItem(window,'Format','Choose Format',['10MB','50MB','100MB'],0,False)
# # # # # # if ok:
# # # # # #     print(item)

# # # # # combo=QComboBox(window)
# # # # # combo.addItems(['10MB','50MB','100MB'])
# # # # # combo.setGeometry(200,160,100,30)
# # # # # combo.setStyleSheet('background-color:white;color:black;border:1px solid black; border-radius:10px')
# # # # # combo.currentTextChanged.connect(lambda :print(combo.currentText()))

# # # # # input_box.show()
# # # # # browse_button.show()
# # # # # button_show.show()
# # # # # combo.show()
# # # # # window.show()
# # # # # sys.exit(app.exec())
# # # # import sys
# # # # from PyQt6.QtWidgets import QApplication,QMainWindow,QLineEdit,QPushButton,QFileDialog
# # # # from PyQt6.QtGui import QIcon
# # # # from PyQt6.QtCore import Qt

# # # # app=QApplication(sys.argv)

# # # # window=QMainWindow()
# # # # window.setWindowIcon(QIcon('D:/YTDLP/previous-multimedia-option-svgrepo-com (2).ico'))
# # # # window.setStyleSheet('background-color:grey')
# # # # window.resize(600,300)

# # # # button_show=QPushButton('Show',window)
# # # # button_show.setGeometry(428,30,50,30)
# # # # button_show.setStyleSheet('''
# # # #             QPushButton{
# # # #                           background-color:white; border:1px solid black ; border-bottom-right-radius:10px; border-top-right-radius:10px
# # # #                           }
# # # #             QPushButton:hover {
# # # #                           border-color:#3FFDFF;
# # # #                           }
# # # # ''')
# # # # button_show.setCursor(Qt.CursorShape.PointingHandCursor)


# # # # button_browse=QPushButton('Browse',window)
# # # # button_browse.setGeometry(428,100,50,30)
# # # # button_browse.setStyleSheet('''
# # # #             QPushButton{
# # # #                           background-color:white; border:1px solid black ; border-bottom-right-radius:10px; border-top-right-radius:10px
# # # #                           }
# # # #             QPushButton:hover {
# # # #                           border-color:#3FFDFF;
# # # #                           }
# # # # ''')
# # # # button_browse.setCursor(Qt.CursorShape.PointingHandCursor)
# # # # def browse():
# # # #     path_address=QFileDialog.getExistingDirectory(window,'Select Folder')
# # # #     input_path.setText(path_address)
# # # # button_browse.clicked.connect(browse)

# # # # input_box=QLineEdit(window)
# # # # input_box.setPlaceholderText('Enter the URL...')
# # # # input_box.setGeometry(80,30,350,30)
# # # # input_box.setStyleSheet('background-color:white; border:1px solid black ; border-bottom-left-radius:10px; border-top-left-radius:10px')

# # # # input_path=QLineEdit(window)
# # # # input_path.setPlaceholderText('Enter the path...')
# # # # input_path.setGeometry(80,100,350,30)
# # # # input_path.setStyleSheet('background-color:white; border:1px solid black ; border-bottom-left-radius:10px; border-top-left-radius:10px')


# # # # window.show()
# # # # button_show.show()
# # # # button_browse.show()
# # # # input_path.show()
# # # # input_box.show()
# # # # window.setWindowTitle('MedLoader')
# # # # sys.exit(app.exec())

# # # from PyQt6.QtWidgets import QApplication,QMainWindow,QLineEdit,QPushButton,QFileDialog
# # # from PyQt6.QtGui import QIcon
# # # from PyQt6.QtCore import Qt
# # # import sys

# # # app=QApplication(sys.argv)
# # # window=QMainWindow()

# # # window.setWindowIcon(QIcon('D:/YTDLP/previous-multimedia-option-svgrepo-com (2).ico'))
# # # window.setStyleSheet('background-color:grey')
# # # window.setWindowTitle('MedLoader')
# # # window.resize(600,300)

# # # url_box=QLineEdit(window)
# # # url_box.setPlaceholderText('Enter url here...')
# # # url_box.setStyleSheet('background-color:white; border:1px solid black; border-bottom-left-radius:10px; border-top-left-radius:10px')
# # # url_box.setGeometry(100,30,350,30)
# # # url_box.show()

# # # url_btn=QPushButton('Show',window)
# # # url_btn.setGeometry(448,30,50,30)
# # # url_btn.setStyleSheet('''
# # #     QPushButton{
# # #         background-color:white; border:1px solid black; border-bottom-right-radius:10px; border-top-right-radius:10px; font-weight:400
# # #     }
# # #     QPushButton:hover{
# # #         border-color:#23F5ED
# # #     }
# # # ''')
# # # url_btn.setCursor(Qt.CursorShape.PointingHandCursor)
# # # url_btn.show()

# # # path_box=QLineEdit(window)
# # # path_box.setPlaceholderText('Enter path here...')
# # # path_box.setStyleSheet('background-color:white; border:1px solid black; border-bottom-left-radius:10px; border-top-left-radius:10px')
# # # path_box.setGeometry(100,80,350,30)
# # # path_box.show()

# # # path_btn=QPushButton('Browse',window)
# # # path_btn.setGeometry(448,80,50,30)
# # # path_btn.setStyleSheet('''
# # #     QPushButton{
# # #         background-color:white; border:1px solid black; border-bottom-right-radius:10px; border-top-right-radius:10px; font-weight:400
# # #     }
# # #     QPushButton:hover{
# # #         border-color:#23F5ED
# # #     }
# # # ''')
# # # path_btn.setCursor(Qt.CursorShape.PointingHandCursor)
# # # def browse():
# # #     path_address=QFileDialog.getExistingDirectory(window,'Select Folder')
# # #     path_box.setText(path_address)
# # # path_btn.clicked.connect(browse)
# # # path_btn.show()

# # # window.show()
# # # sys.exit(app.exec())

# # import sys
# # from PyQt6.QtWidgets import QApplication,QMainWindow,QLineEdit,QPushButton,QFileDialog,QDialog,QTableWidget,QTableWidgetItem
# # from PyQt6.QtGui import QIcon
# # from PyQt6.QtCore import Qt

# # from main import data_formats

# # app=QApplication(sys.argv)
# # window=QMainWindow()

# # window.setWindowTitle('MedLoader')
# # window.setWindowIcon(QIcon('D:/YTDLP/previous-multimedia-option-svgrepo-com (2).ico'))
# # window.setStyleSheet('background-color:grey')
# # window.resize(600,300)
# # window.show()

# # url_box=QLineEdit(window)
# # url_box.setGeometry(130,30,300,30)
# # url_box.setPlaceholderText('Enter url here....')
# # url_box.setStyleSheet('''background-color:white;
# #                       border:1px solid black;
# #                       border-bottom-left-radius:10px;
# #                       border-top-left-radius:10px''')
# # url_box.show()

# # url_btn=QPushButton('Show',window)
# # url_btn.setGeometry(430,30,70,30)
# # url_btn.setStyleSheet('''
# #                       QPushButton{
# #                       background-color:white;
# #                       border:1px solid black;
# #                       border-bottom-right-radius:10px;
# #                       border-top-right-radius:10px
# #                       }
# #                       QPushButton:hover{
# #                       border-color:#41D7E8
# #                       }
# #                       ''')
# # url_btn.setCursor(Qt.CursorShape.PointingHandCursor)
# # url_btn.clicked.connect(lambda : choice_window.show())
# # url_btn.show()

# # path_box=QLineEdit(window)
# # path_box.setGeometry(130,80,300,30)
# # path_box.setPlaceholderText('Enter path here....')
# # path_box.setStyleSheet('''background-color:white;
# #                       border:1px solid black;
# #                       border-bottom-left-radius:10px;
# #                       border-top-left-radius:10px''')
# # path_box.show()

# # path_btn=QPushButton('Browse',window)
# # path_btn.setGeometry(430,80,70,30)
# # path_btn.setStyleSheet('''
# #                       QPushButton{
# #                       background-color:white;
# #                       border:1px solid black;
# #                       border-bottom-right-radius:10px;
# #                       border-top-right-radius:10px
# #                       }
# #                       QPushButton:hover{
# #                       border-color:#41D7E8
# #                       }
# #                       ''')
# # def browse():
# #     path_address=QFileDialog.getExistingDirectory(window,'Select Folder')
# #     path_box.setText(path_address)
# # path_btn.clicked.connect(browse)
# # path_btn.setCursor(Qt.CursorShape.PointingHandCursor)
# # path_btn.show()

# # choice_window=QDialog(window)
# # choice_window.setWindowTitle('Medloader')
# # choice_window.resize(450,200)

# # choice_btn1=QPushButton('Download')
# # choice_btn2=QPushButton('Download')
# # choice_btn3=QPushButton('Download')

# # choice_btn1.setStyleSheet('''
# #                           QPushButton{
# #                           border:none;
# #                           font-weight:300;
# #                           color:#3A2AEB;
# #                           }
# #                           QPushButton:hover{
# #                           text-decoration:underline;
# #                           }''')
# # choice_btn1.setCursor(Qt.CursorShape.PointingHandCursor)

# # choice_btn2.setStyleSheet('''
# #                           QPushButton{
# #                           border:none;
# #                           font-weight:300;
# #                           color:#3A2AEB;
# #                           }
# #                           QPushButton:hover{
# #                           text-decoration:underline;
# #                           }''')
# # choice_btn2.setCursor(Qt.CursorShape.PointingHandCursor)

# # choice_btn3.setStyleSheet('''
# #                           QPushButton{
# #                           border:none;
# #                           font-weight:300;
# #                           color:#3A2AEB;
# #                           }
# #                           QPushButton:hover{
# #                           text-decoration:underline;
# #                           }''')
# # choice_btn3.setCursor(Qt.CursorShape.PointingHandCursor)
# # # def cell_data1():
# # #     print(choice_table.item(0,0).text())

# # choice_btn1.clicked.connect(lambda :print(choice_table.item(0,0).text()))
# # choice_btn2.clicked.connect(lambda :print(choice_table.item(1,0).text()))
# # choice_btn3.clicked.connect(lambda :print(choice_table.item(2,0).text()))
# # choice_table=QTableWidget(choice_window)
# # choice_table.setRowCount(3)
# # choice_table.setColumnCount(3)
# # choice_table.setItem(0,0,QTableWidgetItem('480p'))
# # choice_table.setItem(1,0,QTableWidgetItem('720px'))
# # choice_table.setItem(2,0,QTableWidgetItem('1080p'))
# # choice_table.setItem(0,1,QTableWidgetItem('50mb'))
# # choice_table.setItem(1,1,QTableWidgetItem('200mb'))
# # choice_table.setItem(2,1,QTableWidgetItem('750mb'))
# # choice_table.setCellWidget(0,2,choice_btn1)
# # choice_table.setCellWidget(1,2,choice_btn2)
# # choice_table.setCellWidget(2,2,choice_btn3)
# # # choice_table.setItem(1,2,QTableWidgetItem('Download'))
# # # choice_table.setItem(2,2,QTableWidgetItem('Download'))



# # # choice_table.setItem(0,0,QTableWidgetItem('download'))
# # # choice_table.setItem(0,4,QTableWidgetItem(''))
# # # choice_table.setItem(0,0,QTableWidgetItem(''))
# # choice_table.setGeometry(70,10,302,92)
# # choice_table.verticalHeader().setVisible(False)
# # choice_table.horizontalHeader().setVisible(False)
# # choice_table.setShowGrid(True)
# # # choice_table.resizeColumnsToContents()
# # # choice_table.resizeRowsToContents()
# # choice_table.setStyleSheet('''border:1px solid black''')
# # # choice_window.exec()
# # print(url_box.text())
# # url=''
# # ydl_opts={
# #     'outtmpl':f'{'D:/YTDLP'}%(title)s.%(ext)s',
# #     'overwrites':True,
# #     'noplaylist':True
# # }
# # def data_clicked():
# #     url=f'{url_box.text()}'
# #     # print(url)
# #     print(data_formats(url,ydl_opts))
# # url_btn.clicked.connect(data_clicked)
# # sys.exit(app.exec())

# # import yt_dlp
# # import sys
# # import math

# # sys.stdout.reconfigure(encoding='Utf-8')
# # url='https://www.youtube.com/watch?v=f9Zpt1PiMOk'
# # ydl_opts={
# #     'noplaylist':True,
# #     'outtmpl':'D:/YTDLP/%(title)s.%(ext)s'
# # }
# # list1=[]
# # list2=[]
# # list3=[]
# # list4=[]
# # list5=[]
# # list6=[]
# # list7=[]
# # list8=[]
# # list9=[]
# # listaudio=[]
# # with yt_dlp.YoutubeDL(ydl_opts) as ydl:
# #     info=ydl.extract_info(url,download=False)
# #     formats=info.get('formats',[])
# #     tbr_list=[f for f in formats if f.get('tbr') is not None and f.get('ext')=='m4a']
# #     for l in tbr_list:
# #         listaudio.append(l['tbr'])
# #         listaudio.sort(reverse=True)
# #     for f in formats:

# #         if f.get('tbr') is not None and f.get('ext')=='mp4':
# #             filesize=math.ceil((f['tbr']*info['duration'])/(8*1024))
# #             if 100<=int(f.get('resolution').split('x')[-1])<=160:
# #                 list1.append(f['tbr'])
# #                 list1.sort(reverse=True)
# #                 print(f'Format ID:{f['format_id']},TBR:{f['tbr']}K,Size:{filesize},Resolution:{f['resolution']}')
# #             elif 161<=int(f.get('resolution').split('x')[-1])<=260:
# #                 list2.append(f['tbr'])
# #                 list2.sort(reverse=True)
# #                 print(f'Format ID:{f['format_id']},TBR:{f['tbr']}K,Size:{filesize},Resolution:{f['resolution']}')
# #             elif 261<=int(f.get('resolution').split('x')[-1])<=400:
# #                 list3.append(f['tbr'])
# #                 list3.sort(reverse=True)
# #                 print(f'Format ID:{f['format_id']},TBR:{f['tbr']}K,Size:{filesize},Resolution:{f['resolution']}')
# #             elif 401<=int(f.get('resolution').split('x')[-1])<=540:
# #                 list4.append(f['tbr'])
# #                 list4.sort(reverse=True)
# #                 print(f'Format ID:{f['format_id']},TBR:{f['tbr']}K,Size:{filesize},Resolution:{f['resolution']}')
# #             elif 541<=int(f.get('resolution').split('x')[-1])<=800:
# #                 list5.append(f['tbr'])
# #                 list5.sort(reverse=True)
# #                 print(f'Format ID:{f['format_id']},TBR:{f['tbr']}K,Size:{filesize},Resolution:{f['resolution']}')
# #             elif 801<=int(f.get('resolution').split('x')[-1])<=1200:
# #                 list6.append(f['tbr'])
# #                 list6.sort(reverse=True)
# #                 print(f'Format ID:{f['format_id']},TBR:{f['tbr']}K,Size:{filesize},Resolution:{f['resolution']}')
# #             elif 1201<=int(f.get('resolution').split('x')[-1])<=1600:
# #                 list7.append(f['tbr'])
# #                 list7.sort(reverse=True)
# #                 print(f'Format ID:{f['format_id']},TBR:{f['tbr']}K,Size:{filesize},Resolution:{f['resolution']}')
# #             elif 1601<=int(f.get('resolution').split('x')[-1])<=2400:
# #                 list8.append(f['tbr'])
# #                 list8.sort(reverse=True)
# #                 print(f'Format ID:{f['format_id']},TBR:{f['tbr']}K,Size:{filesize},Resolution:{f['resolution']}')
# #             elif 2401<=int(f.get('resolution').split('x')[-1]):
# #                 list9.append(f['tbr'])
# #                 list9.sort(reverse=True)
# #                 print(f'Format ID:{f['format_id']},TBR:{f['tbr']}K,Size:{filesize},Resolution:{f['resolution']}')

# #             # print(filesize)
# #             # print(f.keys())
# #     total_list=[list1,list2,list3,list4,list5,list6,list7,list8,list9]
# #     final_list=[f for f in total_list if len(f)>0]
# #     print(len(final_list))
# #     print(len(total_list))
# #     trimmed_list=total_list[:len(final_list)]
# #     print(len(trimmed_list))
# #     data_list=[]
# #     for list in trimmed_list:
# #         for f in formats:
# #          if list[0]==f['tbr']:
# #             if 100<=int(f.get('resolution').split('x')[-1])<=160:
# #                     dict1={}
# #                     dict1.update({'Format_id':f['format_id'],'TBR':f['tbr'],'Resolution':f.get('resolution').split('x')[-1]})
# #                     data_list.append(dict1)
                
            
                
# #             elif 161<=int(f.get('resolution').split('x')[-1])<=260:
# #                 dict2={}
# #                 dict2.update({'Format_id':f['format_id'],'TBR':f['tbr'],'Resolution':f.get('resolution').split('x')[-1]})
# #                 data_list.append(dict2)
                
            
                
# #             elif 261<=int(f.get('resolution').split('x')[-1])<=400:
# #                 dict3={}
# #                 dict3.update({'Format_id':f['format_id'],'TBR':f['tbr'],'Resolution':f.get('resolution').split('x')[-1]})
# #                 data_list.append(dict3)
                
            
                
# #             elif 401<=int(f.get('resolution').split('x')[-1])<=540:
# #                 dict4={}
# #                 dict4.update({'Format_id':f['format_id'],'TBR':f['tbr'],'Resolution':f.get('resolution').split('x')[-1]})
# #                 data_list.append(dict4)
                
            
                
# #             elif 541<=int(f.get('resolution').split('x')[-1])<=800:
# #                 dict5={}
# #                 dict5.update({'Format_id':f['format_id'],'TBR':f['tbr'],'Resolution':f.get('resolution').split('x')[-1]})
# #                 data_list.append(dict5)
                
            
                
# #             elif 801<=int(f.get('resolution').split('x')[-1])<=1200:
# #                 dict6={}
# #                 dict6.update({'Format_id':f['format_id'],'TBR':f['tbr'],'Resolution':f.get('resolution').split('x')[-1]})
# #                 data_list.append(dict6)
                
            
                
# #             elif 1201<=int(f.get('resolution').split('x')[-1])<=1600:
# #                 dict7={}
# #                 dict7.update({'Format_id':f['format_id'],'TBR':f['tbr'],'Resolution':f.get('resolution').split('x')[-1]})
# #                 data_list.append(dict7)
                
            
                
# #             elif 1601<=int(f.get('resolution').split('x')[-1])<=2400:
# #                 dict8={}
# #                 dict8.update({'Format_id':f['format_id'],'TBR':f['tbr'],'Resolution':f.get('resolution').split('x')[-1]})
# #                 data_list.append(dict8)
                
            
                
# #             elif 2401<=int(f.get('resolution').split('x')[-1]):
# #                 dict9={}
# #                 dict9.update({'Format_id':f['format_id'],'TBR':f['tbr'],'Resolution':f.get('resolution').split('x')[-1]})
# #                 data_list.append(dict9)
                
            
                
# #     print(data_list)          # print(f['format_id'],f['resolution'],f['tbr'])
# #     # print(formats)

# from main import data_formats
# # print(data_formats(url,ydl_opts))
# import yt_dlp
# from PyQt6.QtWidgets import QApplication,QMainWindow,QLineEdit,QPushButton,QFileDialog,QDialog,QTableWidget,QTableWidgetItem
# from PyQt6.QtGui import QIcon
# from PyQt6.QtCore import Qt
# import sys

# app=QApplication(sys.argv)
# window=QMainWindow()
# window.resize(600,300)
# window.setWindowTitle('MedLoader')
# window.setStyleSheet('background-color:grey')
# window.setWindowIcon(QIcon('D:/YTDLP/previous-multimedia-option-svgrepo-com (2).ico'))
# window.show()

# url_box=QLineEdit(window)
# url_box.setPlaceholderText('Enter url here...')
# url_box.setGeometry(130,30,300,30)
# url_box.setStyleSheet('''background-color:white;
#                       border-bottom-left-radius:10px;
#                       border-top-left-radius:10px;
#                       border:1px solid black''')
# url_box.show()
# url_btn=QPushButton('Show',window)
# url_btn.setGeometry(430,30,70,30)
# url_btn.setStyleSheet('''QPushButton{
#                       background-color:white;
#                       border-bottom-right-radius:10px;
#                       border-top-right-radius:10px;
#                       border:1px solid black
#                       }
#                       QPushButton:hover{
#                       border-color:#4CDCFC}''')
# url_btn.setCursor(Qt.CursorShape.PointingHandCursor)
# url_btn.show()

# path_box=QLineEdit(window)
# path_box.setPlaceholderText('Enter url here...')
# path_box.setGeometry(130,80,300,30)
# path_box.setStyleSheet('''background-color:white;
#                       border-bottom-left-radius:10px;
#                       border-top-left-radius:10px;
#                       border:1px solid black''')
# path_box.show()
# path_btn=QPushButton('Browse',window)
# path_btn.setGeometry(430,80,70,30)
# path_btn.setStyleSheet('''QPushButton{
#                       background-color:white;
#                       border-bottom-right-radius:10px;
#                       border-top-right-radius:10px;
#                       border:1px solid black
#                       }
#                       QPushButton:hover{
#                       border-color:#4CDCFC}''')
# path_btn.setCursor(Qt.CursorShape.PointingHandCursor)
# def browse():
#     path_address=QFileDialog.getExistingDirectory(window,'Select Folder')
#     path_box.setText(path_address)
# path_btn.clicked.connect(browse)
# path_btn.show()
# # choice_window=QDialog(window)
# # choice_window.setWindowTitle('MedLoader')
# # # choice_window.setGeometry(10,10,300,100)
# # choice_window.resize(420,200)
# # choice_table=QTableWidget(choice_window)
# # choice_table.setRowCount(5)
# # choice_table.setColumnCount(3)
# # choice_table.setItem(0,0,QTableWidgetItem('144px'))
# # choice_table.setItem(0,1,QTableWidgetItem('400MB'))
# # # choice_table.setItem(0,2,QTableWidgetItem('Download'))
# # choice_table.setItem(1,0,QTableWidgetItem('240px'))
# # choice_table.setItem(1,1,QTableWidgetItem('1GB'))
# # # choice_table.setItem(1,2,QTableWidgetItem('Download'))
# # choice_table.setItem(2,0,QTableWidgetItem('360px'))
# # choice_table.setItem(2,1,QTableWidgetItem('3GB'))
# # # choice_table.setItem(2,2,QTableWidgetItem('Download'))
# # choice_table.setItem(3,0,QTableWidgetItem('480px'))
# # choice_table.setItem(3,1,QTableWidgetItem('4GB'))
# # # choice_table.setItem(3,2,QTableWidgetItem('Download'))
# # choice_table.setItem(4,0,QTableWidgetItem('720px'))
# # choice_table.setItem(4,1,QTableWidgetItem('5GB'))
# # # choice_table.setItem(4,2,QTableWidgetItem('Download'))
# # choice_table.setGeometry(0,0,400,200)
# # choice_table.verticalHeader().setVisible(False)
# # choice_table.horizontalHeader().setVisible(False)
# # choice_btn1=QPushButton('Download')
# # choice_btn1.setStyleSheet('''QPushButton{
# #                          font-weight:400;
# #                          color:#3448FF;
# #                           border:none;}
# #                          QPushButton:hover{
# #                          text-decoration:underline}''')
# # choice_btn1.setCursor(Qt.CursorShape.PointingHandCursor)
# # choice_table.setCellWidget(0,2,choice_btn1)
# # choice_btn2=QPushButton('Download')
# # choice_btn2.setStyleSheet('''QPushButton{
# #                          font-weight:400;
# #                          color:#3448FF;
# #                           border:none;}
# #                          QPushButton:hover{
# #                          text-decoration:underline}''')
# # choice_btn2.setCursor(Qt.CursorShape.PointingHandCursor)
# # choice_table.setCellWidget(1,2,choice_btn2)
# # choice_btn3=QPushButton('Download')
# # choice_btn3.setStyleSheet('''QPushButton{
# #                          font-weight:400;
# #                          color:#3448FF;
# #                           border:none;}
# #                          QPushButton:hover{
# #                          text-decoration:underline}''')
# # choice_btn3.setCursor(Qt.CursorShape.PointingHandCursor)
# # choice_table.setCellWidget(2,2,choice_btn3)
# # choice_btn4=QPushButton('Download')
# # choice_btn4.setStyleSheet('''QPushButton{
# #                          font-weight:400;
# #                          color:#3448FF;
# #                           border:none;}
# #                          QPushButton:hover{
# #                          text-decoration:underline}''')
# # choice_btn4.setCursor(Qt.CursorShape.PointingHandCursor)
# # choice_table.setCellWidget(3,2,choice_btn4)
# # choice_btn5=QPushButton('Download')
# # choice_btn5.setStyleSheet('''QPushButton{
# #                          font-weight:400;
# #                          color:#3448FF;
# #                           border:none;}
# #                          QPushButton:hover{
# #                          text-decoration:underline}''')
# # choice_btn5.setCursor(Qt.CursorShape.PointingHandCursor)
# # choice_table.setCellWidget(4,2,choice_btn5)
# # choice_window.exec()
# def url_show(link,path):
#     url=link
#     ydl_opts={
#         'noplaylist':True,
#         'outtmpl':f'{path}/%(title)s.%(ext)s'
        
#     }
#     test_window=QDialog(window)
#     test_window.resize(450,200)
#     test_table=QTableWidget(test_window)
#     audio=data_formats(url,ydl_opts)[0]
#     print(audio)
#     data=data_formats(url,ydl_opts)[1:]
#     print(data)
#     print(len(data))
#     test_table.setGeometry(0,0,400,200)
#     test_table.setRowCount(len(data))
#     test_table.setColumnCount(3)
#     x=0
#     # z=0
#     # print(data)
#     id=None
#     while x<len(data):
#         print(x)
#         print(data[x].get('Resolution'))
#         print(data[x].get('Filesize'))
#         print(data[x])
#         test_table.setItem(x,0,QTableWidgetItem(str(f'{data[x].get('Resolution')}px')))
#         test_table.setItem(x,1,QTableWidgetItem(str(f'{data[x].get('Size')}MB')))
#         test_btn=QPushButton('Download')
#         test_btn.setStyleSheet('''QPushButton{
#                             font-weight:400;
#                             color:#3448FF;
#                             border:none;}
#                             QPushButton:hover{
#                             text-decoration:underline}''')
#         test_btn.setCursor(Qt.CursorShape.PointingHandCursor)
#         id=''
#         # test_btn.clicked.connect(lambda : print(x))
#         def click(checked,r=x):
#             id=f'{data[r].get('Format_id')}+{audio.get('Format_id')}'
#             ydl_opts={
#             'format':id,
#             'nolibrary':True,
#             'outtmpl':f'{path}%(title)s.%(ext)s',
#             'overwrites':True,
#             'postprocessor_args': ['-c', 'copy'],
#             'retries':10,
#             }
#             with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#                 ydl.download([link])

#         test_btn.clicked.connect(click)
#         # print(data[x].get('Format_id'),data[x].get('Resolution'))
#         test_table.setCellWidget(x,2,test_btn)
#         print(id)
        
        
#         # test_btn.clicked.connect(lambda : print(data[x].get('Format_id')))
#         x+=1
#     print(id)
#     # test_table.cellClicked.connect(lambda row,col:print(row,col))
#     # if len(data)==1:
#     #     test_btn=QPushButton('Download')
#     #     test_btn.setStyleSheet('''QPushButton{
#     #                          font-weight:400;
#     #                          color:#3448FF;
#     #                           border:none;}
#     #                          QPushButton:hover{
#     #                          text-decoration:underline}''')
#     #     test_btn.setCursor(Qt.CursorShape.PointingHandCursor)
#     #     test_table.setCellWidget(0,2,test_btn)
#     # elif len(data)==2:
#     #     test_btn=QPushButton('Download')
#     #     test_btn.setStyleSheet('''QPushButton{
#     #                          font-weight:400;
#     #                          color:#3448FF;
#     #                           border:none;}
#     #                          QPushButton:hover{
#     #                          text-decoration:underline}''')
#     #     test_btn.setCursor(Qt.CursorShape.PointingHandCursor)
#     #     test_table.setCellWidget(,2,test_btn)
#     # elif len(data)==1:
#     #     test_btn=QPushButton('Download')
#     #     test_btn.setStyleSheet('''QPushButton{
#     #                          font-weight:400;
#     #                          color:#3448FF;
#     #                           border:none;}
#     #                          QPushButton:hover{
#     #                          text-decoration:underline}''')
#     #     test_btn.setCursor(Qt.CursorShape.PointingHandCursor)
#     #     test_table.setCellWidget(0,2,test_btn)
#     # elif len(data)==1:
#     #     test_btn=QPushButton('Download')
#     #     test_btn.setStyleSheet('''QPushButton{
#     #                          font-weight:400;
#     #                          color:#3448FF;
#     #                           border:none;}
#     #                          QPushButton:hover{
#     #                          text-decoration:underline}''')
#     #     test_btn.setCursor(Qt.CursorShape.PointingHandCursor)
#     #     test_table.setCellWidget(0,2,test_btn)
#     # elif len(data)==1:
#     #     test_btn=QPushButton('Download')
#     #     test_btn.setStyleSheet('''QPushButton{
#     #                          font-weight:400;
#     #                          color:#3448FF;
#     #                           border:none;}
#     #                          QPushButton:hover{
#     #                          text-decoration:underline}''')
#     #     test_btn.setCursor(Qt.CursorShape.PointingHandCursor)
#     #     test_table.setCellWidget(0,2,test_btn)
#     # elif len(data)==1:
#     #     test_btn=QPushButton('Download')
#     #     test_btn.setStyleSheet('''QPushButton{
#     #                          font-weight:400;
#     #                          color:#3448FF;
#     #                           border:none;}
#     #                          QPushButton:hover{
#     #                          text-decoration:underline}''')
#     #     test_btn.setCursor(Qt.CursorShape.PointingHandCursor)
#     #     test_table.setCellWidget(0,2,test_btn)
#     # elif len(data)==1:
#     #     test_btn=QPushButton('Download')
#     #     test_btn.setStyleSheet('''QPushButton{
#     #                          font-weight:400;
#     #                          color:#3448FF;
#     #                           border:none;}
#     #                          QPushButton:hover{
#     #                          text-decoration:underline}''')
#     #     test_btn.setCursor(Qt.CursorShape.PointingHandCursor)
#     #     test_table.setCellWidget(0,2,test_btn)
#     # elif len(data)==1:
#     #     test_btn=QPushButton('Download')
#     #     test_btn.setStyleSheet('''QPushButton{
#     #                          font-weight:400;
#     #                          color:#3448FF;
#     #                           border:none;}
#     #                          QPushButton:hover{
#     #                          text-decoration:underline}''')
#     #     test_btn.setCursor(Qt.CursorShape.PointingHandCursor)
#     #     test_table.setCellWidget(0,2,test_btn)
#     # elif len(data)==1:
#     #     test_btn=QPushButton('Download')
#     #     test_btn.setStyleSheet('''QPushButton{
#     #                          font-weight:400;
#     #                          color:#3448FF;
#     #                           border:none;}
#     #                          QPushButton:hover{
#     #                          text-decoration:underline}''')
#     #     test_btn.setCursor(Qt.CursorShape.PointingHandCursor)
#     #     test_table.setCellWidget(0,2,test_btn)


#     # for d in data:

#     test_window.exec()
#     # url_btn.clicked.connect(lambda: test_window.exec())
# url_btn.clicked.connect(lambda: url_show(url_box.text(),path_box.text()))


# sys.exit(app.exec())
import yt_dlp
import shutil
ffmpeg_address=shutil.which('ffmpeg')
from main import data_formats
from PyQt6.QtWidgets import QApplication,QMainWindow,QLabel,QProgressBar,QLineEdit,QPushButton,QFileDialog,QTableWidget,QTableWidgetItem,QDialog
from PyQt6.QtGui import QIcon
from PyQt6.QtCore import Qt,QThread,pyqtSignal
import sys

app=QApplication(sys.argv)
window=QMainWindow()
window.setWindowTitle('MedLoader')
window.resize(550,300)
window.setStyleSheet('background-color:grey')
window.setWindowIcon(QIcon('D:/YTDLP/previous-multimedia-option-svgrepo-com (2).ico'))
window.show()

url_box=QLineEdit(window)
url_box.setGeometry(100,30,300,30)
url_box.setStyleSheet('''background-color:white;
                      border:1px solid black;
                      border-bottom-left-radius:10px;
                      border-top-left-radius:10px''')
url_box.setPlaceholderText('Enter url here...')
url_box.show()
url_btn=QPushButton('Show',window)
url_btn.setGeometry(400,30,70,30)
url_btn.setStyleSheet('''QPushButton{
                      background-color:white;
                      border:1px solid black;
                      border-bottom-right-radius:10px;
                      border-top-right-radius:10px}
                      QPushButton:hover{
                      border-color:#0EF0E9}''')
url_btn.setCursor(Qt.CursorShape.PointingHandCursor)
path_box=QLineEdit(window)
path_box.setGeometry(100,80,300,30)
path_box.setStyleSheet('''background-color:white;
                      border:1px solid black;
                      border-bottom-left-radius:10px;
                      border-top-left-radius:10px''')
path_box.setPlaceholderText('Enter url here...')
path_box.show()
path_btn=QPushButton('Browse',window)
path_btn.setGeometry(400,80,70,30)
path_btn.setStyleSheet('''QPushButton{
                      background-color:white;
                      border:1px solid black;
                      border-bottom-right-radius:10px;
                      border-top-right-radius:10px}
                      QPushButton:hover{
                      border-color:#0EF0E9}''')
path_btn.setCursor(Qt.CursorShape.PointingHandCursor)
def browse():
    path_address=QFileDialog.getExistingDirectory(window,'Select Folder')
    path_box.setText(path_address)
path_btn.clicked.connect(browse)
data_dict=[{'ID': '91', 'Resolution': '144', 'Size': 14}, {'ID': '92', 'Resolution': '240', 'Size': 26}, {'ID': '93', 'Resolution': '360', 'Size': 56}, {'ID': '94', 'Resolution': '480', 'Size': 96}, {'ID': '300', 'Resolution': '720', 'Size': 272}, {'ID': '301', 'Resolution': '1080', 'Size': 482}]
audio_dict={'ID': '140', 'Resolution': 'audio only', 'Size': 10}
# url_btn.clicked.connect(lambda: data('https://www.youtube.com/watch?v=cixfoty-dy4','D:/YTDLP'))
# url_btn.clicked.connect(lambda: data(data_dict,audio_dict))
url_btn.clicked.connect(lambda: data(url_box.text(),path_box.text()))

# progress_label=QLabel('starting window',progress_window)
# progress_label.setGeometry(5,5,100,30)
# progress_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
# progress_label.setStyleSheet('border:1px solid black')
# progress_label.show()
def data(url,path):
    table_window=QDialog(window)
    table_window.setWindowTitle('MedLoader')
    table_window.resize(410,250)
    table_choice=QTableWidget(table_window)
    table_choice.setGeometry(0,0,350,250)
    table_choice.verticalHeader().setVisible(False)
    table_choice.horizontalHeader().setVisible(False)
    data_dict,audio_dict=data_formats(url,path)
    print(f'{data_dict}\n{audio_dict}')
    # return data_dict,audio_dict
    table_choice.setRowCount(len(data_dict))
    # print(len(data_dict))
    table_choice.setColumnCount(3)
    for index,d in enumerate(data_dict):
        table_btn=QPushButton('Download')
        table_btn.setStyleSheet('''QPushButton{
                                color:#0700FF;
                                border:none}
                                QPushButton:hover{
                                text-decoration:underline}''')
        table_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        def capture(checked,r=index):
            print(table_choice.item(r,0).text())
            print(data_dict[r]['ID'])
            fmt_id=f'{data_dict[r]['ID']}+{audio_dict['ID']}'
            # print(id)
            # print(data_dict)
            # for ind,di in enumerate(data_dict):
            #     print(di)
            progress_window=QDialog(table_window)
            progress_window.setWindowTitle('Downloading')
            progress_window.resize(350,100)
            # progress_label=QLabel('starting window',progress_window)
            # progress_label.setGeometry(5,5,100,30)
            # progress_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            # progress_label.setStyleSheet('border:1px solid black')
            # progress_label.show()
            progress_bar = QProgressBar(progress_window)
            progress_bar.setGeometry(5, 5, 300, 15)
            progress_bar.setRange(0, 100)
            progress_bar.setValue(0)
            # bar_stop=QPushButton('Stop',progress_window)
            # bar_stop.setGeometry(250,25,80,20)
            # bar_stop.setStyleSheet('''QPushButton{
            #             background-color:white;
            #             border:1px solid black;
            #             border-radius:5px}
            #             QPushButton:hover{
            #             border-color:#0EF0E9}''')
            # bar_stop.setCursor(Qt.CursorShape.PointingHandCursor)
            # bar_start=QPushButton('Start',progress_window)
            # bar_start.setGeometry(20,25,80,20)
            # bar_start.setStyleSheet('''QPushButton{
            #             background-color:white;
            #             border:1px solid black;
            #             border-radius:5px}
            #             QPushButton:hover{
            #             border-color:#0EF0E9}''')
            # bar_start.setCursor(Qt.CursorShape.PointingHandCursor)
            progress_window.show()

            # thread=QThread()
            class DownloadThread(QThread):
                progress=pyqtSignal(int)

                def __init__(self,url,path,fmt_id):
                    super().__init__()
                    self.url=url
                    self.path=path
                    self.fmt_id=fmt_id
                def progress_hook(self,d):
                    if d['status']=='downloading':
                        percent=int(float(d.get('_percent_str').strip().replace('%','')))
                        self.progress.emit(percent)
                    elif d['status']=='finished':
                        self.progress.emit(99)

                def run(self):
                    ydl_opts={
                        'ffmpeg_location':r'C:/ffmpeg/bin',
                        'noplaylist':True,
                        'overwrites':True,
                        # 'continuedl':True,
                        'outtmpl':f'{self.path}/%(title)s.%(ext)s',
                        'format':self.fmt_id,
                        'merge_output_format': 'mp4',
                        'progress_hooks':[self.progress_hook],
                        # 'http_chunk_size': 10485760,
                    }
                    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                        # progress_bar.exec()
                        # progress_bar.show()
                        ydl.download([self.url])
                        self.progress.emit(100)
            # def resume():
            #         newThread=DownloadThread(url,path,fmt_id)
            #         newThread.progress.connect(progress_bar.setValue)
            #         table_window._thread=newThread
            #         newThread.start()
            thread=DownloadThread(url,path,fmt_id)
            thread.progress.connect(progress_bar.setValue)
            table_window._thread=thread
            thread.start()
            # bar_stop.clicked.connect(lambda: thread.terminate())
            # bar_start.clicked.connect(resume)
            # bar_stop.show()
            # bar_start.show()
                    # sys.exit()
            
            # thread.run=bg_thread_downloader
            # table_choice._thread=thread
            # thread.start()
            progress_bar.show()
            progress_window.exec()
            # progress_bar.exec()

        table_btn.clicked.connect(capture)
        table_choice.setCellWidget(index,2,table_btn)
        table_choice.setItem(index,0,QTableWidgetItem(f'{d['Resolution']}px'))
        table_choice.setItem(index,1,QTableWidgetItem(f'{d['Size']}mb'))
        
        # print()
    table_window.exec()
# data(data_dict,audio_dict)
#     table_choice.show()
# table_window=QDialog(window)
# table_window.setWindowTitle('MedLoader')
# table_window.resize(410,200)
# table_choice=QTableWidget(table_window)
# table_choice.setGeometry(0,0,300,100)
# table_choice.setRowCount(4)
# table_choice.setColumnCount(3)
# for index,d in enumerate(range(4)):
#     table_choice.setItem(index,0,QTableWidgetItem(f'{d}px'))
# table_window.exec()
# progress_window=QDialog(window)
# progress_window.setWindowTitle('Downloading')
# progress_window.resize(350,50)
# bar_stop=QPushButton('Stop',progress_window)
# bar_stop.setGeometry(20,25,80,20)
# bar_stop.setStyleSheet('''QPushButton{
#             background-color:white;
#             border:1px solid black;
#             border-radius:5px}
#             QPushButton:hover{
#             border-color:#0EF0E9}''')
# bar_stop.setCursor(Qt.CursorShape.PointingHandCursor)
# bar_start=QPushButton('Start',progress_window)
# bar_start.setGeometry(250,25,80,20)
# bar_start.setStyleSheet('''QPushButton{
#             background-color:white;
#             border:1px solid black;
#             border-radius:5px}
#             QPushButton:hover{
#             border-color:#0EF0E9}''')
# bar_start.setCursor(Qt.CursorShape.PointingHandCursor)
# progress_window.show()
# progress_bar = QProgressBar(progress_window)
# progress_bar.setGeometry(15, 5, 330, 15)
# progress_bar.setRange(0, 100)
# progress_bar.setValue(50)
# progress_bar.show()
# # from PyQt6.QtWidgets import QProgressBar

# progress_label=QLabel('starting window',progress_window)
# progress_label.setGeometry(25,10,300,20)
# progress_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
# progress_label.setStyleSheet('''border:1px solid black;
#                              border-radius:5px;
#                              background:linear-gradient(to right,blue 60%,red 40%)''')
# progress_label.show()

path_btn.show()
url_btn.show()

sys.exit(app.exec())