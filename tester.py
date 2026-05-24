# # from main import data_formats
# # url='https://www.youtube.com/watch?v=Ecj7LKRzRyI'
# # ydl_opts={
# #     'outtmpl':f'{'D://YTDLP'}%(title)s.%(ext)s',
# #     'overwrites':True,
# #     'noplaylist':True
# # }
# # print(data_formats(url,ydl_opts))
# import time
# start=time.perf_counter()

# import sys
# sys.stdout.reconfigure(encoding='Utf-8')
# import yt_dlp
# import requests
# from PyQt6.QtWidgets import QLabel,QApplication,QMainWindow
# from PyQt6.QtGui import QPixmap
# from PyQt6.QtCore import Qt
# with yt_dlp.YoutubeDL({'extract_flat':True}) as ydl:
#     results=ydl.extract_info('ytsearch1: top pakistani songs',download=False)
#     for video in results['entries']:
#         print(video['title'])
#         print(video['url'])
#         print(video['id'])
#         video_id=video['id']
#         thumbnail = f'https://i.ytimg.com/vi/{video_id}/maxresdefault.jpg'
#         print(thumbnail)
#     # print(results['entries'])
# app=QApplication(sys.argv)
# image_data=requests.get(thumbnail).content
# # print(image_data)
# pixmap=QPixmap()
# pixmap.loadFromData(image_data)
# pixmap=pixmap.scaled(320,180,Qt.AspectRatioMode.KeepAspectRatio,Qt.TransformationMode.SmoothTransformation)


# label=QLabel()
# label.setPixmap(pixmap)
# label.resize(500,400)
# label.show()
# end=time.perf_counter()
# print(end-start)
# sys.exit(app.exec())
import time
start=time.perf_counter()

import sys
import requests 
import yt_dlp
import math
from PyQt6.QtGui import QPixmap,QMouseEvent
from PyQt6.QtWidgets import QApplication,QLabel,QPushButton,QDialog,QMainWindow,QTableWidget,QTableWidgetItem
from PyQt6.QtCore import Qt,QThread,pyqtSignal
sys.stdout.reconfigure(encoding='Utf-8')
app=QApplication(sys.argv)
window=QMainWindow()
window.resize(500,300)
window.show()
with yt_dlp.YoutubeDL({'extract_flat':True, 'noplaylist':True}) as ydl:
    results=ydl.extract_info('ytsearch5: sargoshi song',download=False)
    table=QTableWidget(window)
    table.setRowCount(len(results['entries']))
    table.setColumnCount(1)
    table.setGeometry(0,0,400,200)
    table.resize(400,200)
    labels=[[] for _ in range(len(results['entries']))]
    pixmap=[[] for _ in range(len(results['entries']))]
    threads=[[] for _ in range(len(results['entries']))]
    words=[[] for _ in range(len(results['entries']))]
    thumbs=[[] for _ in range(len(results['entries']))]

    # for index,t in enumerate(thumbs):
    # mouseevent=QMouseEvent()
    # print(dir(mouseevent))
    format_list=[[] for _ in range(len(results))]
    class event(QLabel):
        def __init__(self,window,thumb,url):
            super().__init__(window)
            self.thumb=thumb
            self.url=url
            # self.evt=evt
        def evt(self):
            print('Hello')
        def mousePressEvent(self,evt):
            print('Done')
            print(evt)
            print(self.thumb)
            ydl_opts={'noplaylist':True,
                      }
            dialog=QDialog(window)
            dialog.resize(300,300)
            dialog.show()
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info=ydl.extract_info(self.url,download=False)
                # print(info)
                formats=info.get('formats',[])
                # print(len(formats))
                format_list=[]
                formats_l=[f['format_id'] for f in formats if f.get('tbr') is not None and f.get('ext')=='mp4' and f.get('protocol')=='https' and f.get('vcodec').startswith('avc1') and f.get('audio_channels') is None]
                # print(formats_l)
                x=0
                table=QTableWidget(dialog)
                table.setRowCount(len(formats_l))
                table.setColumnCount(3)
                dld_btns=QPushButton('Download')
                dld_btns.setStyleSheet('''QPushButton{
                                       color:#274DEA}
                                       QPushButton:hover{
                                       text-decoration:underline}''')
                dld_btns.setCursor(Qt.CursorShape.PointingHandCursor)
                # table.setCellWidget(0,2,dld_btns)
                m4a=[f.get('tbr') for f in formats if f.get('ext')=='m4a']
                m4a.sort(reverse=True)
                # print(m4a[0])
                m4a_f=[f.get('format_id') for f in formats if f.get('tbr')==m4a[0]]
                # print(m4a_f)
                for index,f in enumerate(formats):
                    # print(index)
                    # print(f)
                    # print(f.get('vcodec'))
                    if f.get('tbr') is not None and f.get('ext')=='mp4' and f.get('protocol')=='https' and f.get('vcodec').startswith('avc1') and f.get('audio_channels') is None:
                            print(f'-------------------------------- Id {f['format_id']}: Resolution {f.get('format_note','NOne')}\n{self.url}\n{f.get('vcodec')}\n{f.keys()}\n--------------------------------------------------')
                            format_list.append(f.get('format_id'))
                            filesize=(f.get('tbr')*info.get('duration'))/(8*1024)
                            table.setItem(x,0,QTableWidgetItem(f.get('format_note')))
                            table.setItem(x,1,QTableWidgetItem(f'{math.ceil(filesize)}mb'))
                            # table.setItem(x,2,QTableWidgetItem(f.get('format_id')))
                            dld_btns=QPushButton('Download')
                            dld_btns.setStyleSheet('''QPushButton{
                                                color:#274DEA}
                                                QPushButton:hover{
                                                text-decoration:underline}''')
                            dld_btns.setCursor(Qt.CursorShape.PointingHandCursor)
                            threads=[[] for _ in range(len(formats_l))]
                            print(threads)
                            def clik(checked,r=x):
                                # print(r)
                                # print(table.item(r,0).text().split('p'))
                                # print(table.item(r,0).text())
                                for f in formats:
                                    
                                    if f.get('tbr') is not None and f.get('ext')=='mp4' and f.get('protocol')=='https' and f.get('vcodec').startswith('avc1') and f.get('audio_channels') is None:
                                        if table.item(r,0).text()==f.get('format_note'):
                                            # print(f'142-------------------------------- Id {f['format_id']}: Resolution {f.get('format_note','NOne')}\n{self.url}\n{f.get('vcodec')}\n{f.keys()}\n--------------------------------------------------')
                                            print(r)
                                            def download(fmt_id):

                                            # print('Yes')
                                            # print(f.get('format_id'))
                                            # print(f.get('url'))
                                            

                                            # print(f'{f.get('format_id')}+{m4a_f[0]}')
                                            
                                            # ydl_opts={
                                            #     'noplaylist':True,
                                            #     'overwrites':True,
                                            #     # 'format':'137+140',
                                            #     'format':f'{f.get('format_id')}+{m4a_f[0]}',
                                            #     'outtmpl':f'{'D:/YTDLP/'}%(title)s.%(ext)s'
                                            # }
                                            
                                                ydl_opts={
                                                        'noplaylist':True,
                                                        'overwrites':True,
                                                        # 'format':'137+140',
                                                        'format':f'{fmt_id}+{m4a_f[0]}',
                                                        'outtmpl':f'{'D:/YTDLP/'}%(title)s.%(ext)s'
                                                        }
                                                        # print(f'or this one--?{video['url']}')
                                                    # print(f'This one ?---{self.url}')
                                                    # print(f'170-------------------------------- Id {fmt_id}: Resolution {f.get('format_note','NOne')}\n{self.url}\n{f.get('vcodec')}\n{f.keys()}\n--------------------------------------------------')
                                                    # print(r)
                                                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                                                        ydl.download(self.url)
                                                        print('done')
                                            # print(f'175----------Id {f['format_id']}: Resolution {f.get('format_note','NOne')}\n{self.url}\n{f.get('vcodec')}\n{f.keys()}\n--------------------------------------------------')
                                            threads[r]=QThread()
                                            # download(f['format_id'])
                                            threads[r].run=download(f['format_id'])
                                            # thread.run=download
                                            table._thread=threads[r]
                                            threads[r].start()
                                            # print(f'or thi--->{self.url}')
                                            # threadprime=thread(self.url,f.get('format_id'), 'D:\YTDLP',m4a_f[0])
                                            # table._thread=threadprime
                                            # threadprime.start()

                                            # class thread(QThread):
                                            #     # progress=pyqtSignal(str)
                                            #     def __init__(self,url,fmt_id,path,m4a_id):
                                            #         super().__init__()
                                            #         self.url=url
                                            #         self.m4a_id=m4a_id
                                            #         self.path=path
                                            #         self.fmt_id=fmt_id
                                            #     def run(self):
                                            #         ydl_opts={
                                            #         'noplaylist':True,
                                            #         'overwrites':True,
                                            #         # 'format':'137+140',
                                            #         'format':f'{self.fmt_id}+{self.m4a_id}',
                                            #         'outtmpl':f'{self.path}%(title)s.%(ext)s'
                                            #         }
                                            #         # print(f'or this one--?{video['url']}')
                                            #         print(f'This one ?---{self.url}')
                                            #         print(f'-------------------------------- Id {f['format_id']}: Resolution {f.get('format_note','NOne')}\n{self.url}\n{f.get('vcodec')}\n{f.keys()}\n--------------------------------------------------')

                                            #         # with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                                            #         #     ydl.download(self.url)
                                            # print(f'-------------------------------- Id {f['format_id']}: Resolution {f.get('format_note','NOne')}\n{self.url}\n{f.get('vcodec')}\n{f.keys()}\n--------------------------------------------------')

                                            # print(f'or thi--->{self.url}')
                                            # threadprime=thread(self.url,f.get('format_id'), 'D:\YTDLP',m4a_f[0])
                                            # table._thread=threadprime
                                            # threadprime.start()
                            table.setCellWidget(x,2,dld_btns)
                            dld_btns.clicked.connect(clik)
                            print(x)
                            x+=1
                            table.show()
                            dld_btns.show()
                            print(index)



                    # print(len(format_list))
                # print(len(format_list))
                print(format_list)
    for index,i in enumerate(range(len(results['entries']))):

        table.setRowHeight(i,130)
        table.setColumnWidth(i,200)
        words[index].append(index)
    
    for index,video in enumerate(results['entries']):
        # print(video[''])
        video_id=video['id']
        # thumbnail=f'https://i.ytimg.com/vi/{video_id}/maxresdefault.jpg'
        thumbnail=f'https://img.youtube.com/vi/{video_id}/0.jpg'
        
        print(video['url'])
        print(thumbnail)
        # print(len(results['entries']))
        print(video['title'])
        labels[index]=event(table,thumbnail,video['url'])
        img_data=requests.get(thumbnail).content
        pixmap[index]=QPixmap()
        pixmap[index].loadFromData(img_data)
        pixmap[index]=pixmap[index].scaled(300,150,Qt.AspectRatioMode.KeepAspectRatio,Qt.TransformationMode.SmoothTransformation)
        labels[index].resize(300,150)
        labels[index].setGeometry(0,0,300,150)
        labels[index].setPixmap(pixmap[index])
        # print(index)
        table.setCellWidget(index,0,labels[index])
        labels[index].show()
        
        # thumbs[index]=thumb()
        # threads[index]=QThread()
        # threads[index].run=thumbs[index]
        # table._thread=threads[index]
        # threads[index].start()
        labels[index].setCursor(Qt.CursorShape.PointingHandCursor)
        # labels[index].mousePressEvent()
        # labels[index].clicked.connect(lambda checked,r=index: print(r))
        # label.show()
        class Clicked(QLabel):
            def mousePressEvent(self):
                print('Hello')
        click=Clicked()
        print(labels[index])
        print(threads[index])
        print(pixmap[index])
        print(words[index])
    print(labels)
    print(words)
    # print(threads)
    table.show()




    # for index,video in enumerate(results['entries']):
    #     print(video['url'])
    #     video_id=video['id']
    #     thumbnail=f'https://i.ytimg.com/vi/{video_id}/maxresdefault.jpg'
    #     print(thumbnail)
    #     # print(len(results['entries']))
    #     print(video['title'])
    #     def thumb():
    #         labels[index]=QLabel(table)
    #         img_data=requests.get(thumbnail).content
    #         pixmap[index]=QPixmap()
    #         pixmap[index].loadFromData(img_data)
    #         pixmap[index]=pixmap[index].scaled(200,130,Qt.AspectRatioMode.KeepAspectRatio)
    #         labels[index].resize(300,150)
    #         labels[index].setGeometry(15,30,200,130)
    #         labels[index].setPixmap(pixmap[index])
    #         # print(index)
    #         table.setCellWidget(index,0,labels[index])
    #         labels[index].show()
    #     thumbs[index]=thumb()
    #     threads[index]=QThread()
    #     threads[index].run=thumbs[index]
    #     table._thread=threads[index]
    #     threads[index].start()
    #     labels[index].setCursor(Qt.CursorShape.PointingHandCursor)
    #     # label.show()
    #     print(labels[index])
    #     print(threads[index])
    #     print(pixmap[index])
    #     print(words[index])
    # print(labels)
    # print(words)
    # # print(threads)
    # table.show()
end=time.perf_counter()
print(end-start)

sys.exit(app.exec())
