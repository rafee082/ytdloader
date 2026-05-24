# # # # print('Hello world')
###### it's updated
# # # # import yt_dlp
# # # # import sys
# # # # import math
# # # # sys.stdout.reconfigure(encoding='utf-8')
# # # # url='https://www.youtube.com/watch?v=YHUKoSdY-so'

# # # # with yt_dlp.YoutubeDL({'quiet':True}) as ydl:
# # # #     info=ydl.extract_info(url, download=False)
# # # #     formats=info.get('formats',[])
# # # #     # # print(info.get('filesize_approx'))
# # # #     # # print(info.keys())
    
# # # #     # print(info['filesize_approx'])
# # # #     for fo in formats:
# # # #         # print(f.keys())
# # # #         # print(type(info['duration']))
# # # #         if fo.get('tbr') is None:
# # # #             print('None')
# # # #         else:
# # # #             print(f'Id: {fo['format_id']}   Type: {fo['ext']}   Total Bitrate: {fo['tbr']}    Duration: {info['duration']}     Resolution: {fo['resolution']}   Size: {math.ceil((int(fo.get('tbr'))*float(info['duration']))/(8*1024))}\n'  )
# # # # format_id=input('Format: ')
# # # # ydl_opts={
# # # #         'path':'D:/YTDLP/testervideo.mp4',
# # # #         'format':format_id,
# # # #         # 'quiet':True
# # # #         'overwrites':True
# # # #     }
# # # # with yt_dlp.YoutubeDL(ydl_opts) as ydl:
# # # #     ydl.download([url])
# # # #     # # print(info.keys())
# # # #     # print(formats)

# # # # # import sys
# # # # # print(sys.executable)

# # # import sys
# # # import math
# # # import yt_dlp

# # # sys.stdout.reconfigure(encoding='utf-8');
# # # url='https://www.youtube.com/watch?v=Hhcabi6IvBM'

# # # # with yt_dlp.YoutubeDL({'quiet':True}) as ydl:
# # # with yt_dlp.YoutubeDL() as ydl:
# # #     info=ydl.extract_info(url,download=False)
# # #     formats=info.get('formats',[])
# # #     for fo in formats:
# # #         # print(fo.keys())
# # #         if fo['tbr'] is not None:
# # #             print(f'\n\nID: {fo['format_id']}\nResolution: {fo['resolution']}\nSize : {math.ceil((int(fo['tbr'])*info['duration'])/(1024*8))}MB\n\n')
# # #     # print(formats.keys())
# # # custom_format=input('\nEnter the Format: ')
# # # custom_path=input('\nInput Path: ')
# # # ydl_opts={
# # #     'outtmpl':f'{custom_path}/%(title)s.%(ext)s',
# # #     'format':custom_format,
# # #     'overwrites':True,
# # # }
# # # with yt_dlp.YoutubeDL(ydl_opts) as ydl:
# # #     ydl.download([url])


# # # if __name__=="__main__":
# # def data_formats(uril,opts):
# #     import yt_dlp
# #     import sys
# #     import math
# #     import itertools
# #     print('function called')
# #     with yt_dlp.YoutubeDL(opts) as ydl:
# #             sys.stdout.reconfigure(encoding='Utf-8')
# #             info=ydl.extract_info(uril,download=False)
# #             # print(info)
# #             formats=info.get('formats',[])
            
# #             list1=[]
# #             list2=[]
# #             list3=[]
# #             list4=[]
# #             list5=[]
# #             list6=[]
# #             list7=[]
# #             list8=[]
# #             list9=[]
# #             list10=[]
# #             listaudio=[]
# #             x=0
# #             new_list=[f for f in formats if f['ext']=='m4a' and f['tbr'] is not None]
# #             # print(new_list)
# #             # def formats():
# #             for z in new_list:
# #                 listaudio.append(z.get('tbr'))
# #                 listaudio.sort(reverse=True)
# #             for f in formats:
# #                 # print(f)
# #                 # print(f['tbr'])
# #                 # print(info['duration'])
# #                 if f['tbr'] is not None:
# #                     math.ceil(filesize:=(f['tbr']*info['duration'])/(8*1024))
# #                     # print(f)
# #                     # if f['ext']=='m4a':
# #                     #     # print(f'Format ID:{f['resolution']}; TBR:{f['tbr']}')
# #                     #     listaudio.append(f.get('tbr'))
# #                     #     listaudio.sort(reverse=True)
# #                     #     # print(f['tbr'])
# #                     if f.get('tbr')==listaudio[0]:
# #                         x+=1
# #                         # print(f'Format ID:{f['format_id']}; TBR:{f['tbr']}')

# #                         # if f['resolution'].split(' ')[-1]=='only':
# #                     # if f['ext']=='m4a':
                    
# #                     # print(f['resolution'].split('x')[-1])
# #                     if f['ext']=='mp4':
# #                         if 100<=int(f['resolution'].split('x')[-1])<=160:
# #                             # print(f.get('tbr'),f.get('resolution'))
# #                             list1.append(f.get('tbr'))
# #                             list1.sort(reverse=True)
# #                             # print(1)
# #                             if f.get('tbr')==list1[0]:
# #                                 dict1={'format_code':f['format_id'],'file_size':filesize,'resolution':f['resolution'].split('x')[-1]}
# #                                 # print(f'Format ID:{f['format_id']}')
# #                                 # return dict1
                        
# #                         elif 161<=int(f['resolution'].split('x')[-1])<=260:
# #                             # print(f.get('tbr'),f.get('resolution'))
# #                             # print('2')
# #                             list2.append(f.get('tbr'))
# #                             list2.sort(reverse=True)
# #                             if f.get('tbr')==list2[0]:
# #                                 dict2={'format_code':f['format_id'],'file_size':filesize,'resolution':f['resolution'].split('x')[-1]}
# #                                 # print(f'Format ID:{f['format_id']}')
# #                                 # return dict2
                        
# #                         elif 261<=int(f['resolution'].split('x')[-1])<=400:
# #                             # print(f.get('tbr'),f.get('resolution'))
# #                             list3.append(f.get('tbr'))
# #                             list3.sort(reverse=True)
# #                             if f.get('tbr')==list3[0]:
# #                                 dict3={'format_code':f['format_id'],'file_size':filesize,'resolution':f['resolution'].split('x')[-1]}
# #                                 # print(f'Format ID:{f['format_id']}')
# #                                 # return dict3
                        
# #                         elif 401<=int(f['resolution'].split('x')[-1])<=540:
# #                             # print(f.get('tbr'),f.get('resolution'))
# #                             list4.append(f.get('tbr'))
# #                             list4.sort(reverse=True)
# #                             if f.get('tbr')==list4[0]:
# #                                 dict4={'format_code':f['format_id'],'file_size':filesize,'resolution':f['resolution'].split('x')[-1]}
# #                                 # print(f'Format ID:{f['format_id']}')
# #                                 # return dict4
                        
# #                         elif 541<=int(f['resolution'].split('x')[-1])<=800:
# #                             # print(f.get('tbr'),f.get('resolution'))
# #                             list5.append(f.get('tbr'))
# #                             list5.sort(reverse=True)
# #                             if f.get('tbr')==list5[0]:
# #                                 dict5={'format_code':f['format_id'],'file_size':filesize,'resolution':f['resolution'].split('x')[-1]}
# #                                 # print(f'Format ID:{f['format_id']}')
# #                                 # return dict5
                        
# #                         elif 801<=int(f['resolution'].split('x')[-1])<=1200:
# #                             # print(f.get('tbr'),f.get('resolution'))
# #                             list6.append(f.get('tbr'))
# #                             list6.sort(reverse=True)
# #                             if f.get('tbr')==list6[0]:
# #                                 dict6={'format_code':f['format_id'],'file_size':filesize,'resolution':f['resolution'].split('x')[-1]}
# #                                 # print(f'Format ID:{f['format_id']}')
# #                                 # return dict6
                        
# #                         elif 1201<=int(f['resolution'].split('x')[-1])<=1600:
# #                             # print(f.get('tbr'),f.get('resolution'))
# #                             list7.append(f.get('tbr'))
# #                             list7.sort(reverse=True)
# #                             if f.get('tbr')==list7[0]:
# #                                 dict7={'format_code':f['format_id'],'file_size':filesize,'resolution':f['resolution'].split('x')[-1]}
# #                                 # print(f'Format ID:{f['format_id']}')
# #                                 # return dict7
                        
# #                         elif 1601<=int(f['resolution'].split('x')[-1])<=2400:
# #                             # print(f.get('tbr'),f.get('resolution'))
# #                             list8.append(f.get('tbr'))
# #                             list8.sort(reverse=True)
# #                             if f.get('tbr')==list8[0]:
# #                                 dict8={'format_code':f['format_id'],'file_size':filesize,'resolution':f['resolution'].split('x')[-1]}
# #                                 # print(f'Format ID:{f['format_id']}')
# #                                 # return dict8
                                
                        
# #                         elif 2401<=int(f['resolution'].split('x')[-1]):
# #                             # print(f.get('tbr'),f.get('resolution'))
# #                             list9.append(f.get('tbr'))
# #                             list9.sort(reverse=True)
# #                             if f.get('tbr')==list9[0]:
# #                                 dict9={'format_code':f['format_id'],'file_size':filesize,'resolution':f['resolution'].split('x')[-1]}
# #                                 # print(f'Format ID:{f['format_id']}')
# #                                 # return dict9
                        
                        

# #                         # print(f'Format Id:{f['format_id']}; Extension:{f['ext']}; TBR:{f['tbr']}; Size:{filesize}; Resolution:{f['resolution']}')
# #                         # list.append(f['format_id'])
# #                 # x+=1
            
# #             total_list=[list1,list2,list3,list4,list5,list6,list7,list8,list9,list10]
# #             lnum=0
# #             for l in total_list:
# #                 if len(l)>0:
# #                         lnum+=1
# #             # print(lnum)
# #             # print(dict5)
            
# #             if lnum==1:
# #                 data={'144':dict1}
# #             elif lnum==2:
# #                 data={'144':dict1,'240':dict2}
# #             elif lnum==3:
# #                 data={'144':dict1,'240':dict2,'360':dict3}
# #             elif lnum==4:
# #                 data={'144':dict1,'240':dict2,'360':dict3,'480':dict4}
# #             elif lnum==5:
# #                 data={'144':dict1,'240':dict2,'360':dict3,'480':dict4,'720':dict5}
# #             elif lnum==6:
# #                 data={'144':dict1,'240':dict2,'360':dict3,'480':dict4,'720':dict5,'1080':dict6}
# #             elif lnum==7:
# #                 data={'144':dict1,'240':dict2,'360':dict3,'480':dict4,'720':dict5,'1080':dict6,'1440':dict7}
# #             elif lnum==8:
# #                 data={'144':dict1,'240':dict2,'360':dict3,'480':dict4,'720':dict5,'1080':dict6,'1440':dict7,'4k':dict8}
# #             elif lnum==9:
# #                 data={'144':dict1,'240':dict2,'360':dict3,'480':dict4,'720':dict5,'1080':dict6,'1440':dict7,'4k':dict8,'8k':dict9}
# #             # test_data={'144':dict1,'240':dict2,'360':dict3,'480':dict4,'720':dict5,'1080':dict6,'1440':dict7,'4k':dict8,'8k':dict9}
# #             # data=dict(itertools.islice(test_data.items(),lnum))
# #             # print(data)
# #             return data
# #             # return lnum
# #         # print(f'Audio={listaudio}\n144px={list1}\n240px={list2}\n360px={list3}\n480px={list4}\n720px={list5}\n1080px={list6}\n2K={list7}\n4K={list8}\n8K={list9}\n')
# #         # print(x)
# #             # total_list_num()
# #     # data_formats(url,ydl_opts)               
# # if __name__=="__main__":
# #     url='https://www.youtube.com/watch?v=Ecj7LKRzRyI'
# #     ydl_opts={
# #         'outtmpl':f'{'D://YTDLP'}%(title)s.%(ext)s',
# #         'overwrites':True,
# #         'noplaylist':True
# #     }
# #     data_formats(url,ydl_opts)

# import yt_dlp
# import sys
# import math

# sys.stdout.reconfigure(encoding='Utf-8')
# url='https://www.youtube.com/watch?v=6Zy5VLcEbZc'
# ydl_opts={
#     'noplaylist':True,
#     'outtmpl':'D:/YTDLP/%(title)s.%(ext)s'

# }
# def data_formats(uri,opts):
#     list1=[]
#     list2=[]
#     list3=[]
#     list4=[]
#     list5=[]
#     list6=[]
#     list7=[]
#     list8=[]
#     list9=[]
#     listaudio=[]
#     data_list=[]
#     with yt_dlp.YoutubeDL(opts) as ydl:
#         info=ydl.extract_info(uri,download=False)
#         formats=info.get('formats',[])
#         tbr_list=[f for f in formats if f.get('tbr') is not None and f.get('ext')=='m4a']
#         for l in tbr_list:
#             listaudio.append(l['tbr'])
#             listaudio.sort(reverse=True)
#         for f in formats:
#             # print(f'Protocols=========================={f.get('protocol')}')
#             if f.get('ext')=='m4a':
#                 if f.get('tbr')==listaudio[0]:
#                     dictaudio={}
#                     dictaudio.update({'Format_id':f['format_id'],'TBR':f['tbr'],'Resolution':f.get('resolution').split('x')[-1]})
#                     data_list.append(dictaudio)
#             if f.get('tbr') is not None and f.get('ext')=='mp4'and f.get('protocol')=='https':
#                 filesize=math.ceil((f['tbr']*info['duration'])/(8*1024))
#                 if 100<=int(f.get('resolution').split('x')[-1])<=160:
#                     list1.append(f['tbr'])
#                     list1.sort(reverse=True)
#                     # print(f'Format ID:{f['format_id']},TBR:{f['tbr']}K,Size:{filesize},Resolution:{f['resolution']}')
#                 elif 161<=int(f.get('resolution').split('x')[-1])<=260:
#                     list2.append(f['tbr'])
#                     list2.sort(reverse=True)
#                     # print(f'Format ID:{f['format_id']},TBR:{f['tbr']}K,Size:{filesize},Resolution:{f['resolution']}')
#                 elif 261<=int(f.get('resolution').split('x')[-1])<=400:
#                     list3.append(f['tbr'])
#                     list3.sort(reverse=True)
#                     # print(f'Format ID:{f['format_id']},TBR:{f['tbr']}K,Size:{filesize},Resolution:{f['resolution']}')
#                 elif 401<=int(f.get('resolution').split('x')[-1])<=540:
#                     list4.append(f['tbr'])
#                     list4.sort(reverse=True)
#                     # print(f'Format ID:{f['format_id']},TBR:{f['tbr']}K,Size:{filesize},Resolution:{f['resolution']}')
#                 elif 541<=int(f.get('resolution').split('x')[-1])<=800:
#                     list5.append(f['tbr'])
#                     list5.sort(reverse=True)
#                     # print(f'Format ID:{f['format_id']},TBR:{f['tbr']}K,Size:{filesize},Resolution:{f['resolution']}')
#                 elif 801<=int(f.get('resolution').split('x')[-1])<=1200:
#                     list6.append(f['tbr'])
#                     list6.sort(reverse=True)
#                     # print(f'Format ID:{f['format_id']},TBR:{f['tbr']}K,Size:{filesize},Resolution:{f['resolution']}')
#                 elif 1201<=int(f.get('resolution').split('x')[-1])<=1600:
#                     list7.append(f['tbr'])
#                     list7.sort(reverse=True)
#                     # print(f'Format ID:{f['format_id']},TBR:{f['tbr']}K,Size:{filesize},Resolution:{f['resolution']}')
#                 elif 1601<=int(f.get('resolution').split('x')[-1])<=2400:
#                     list8.append(f['tbr'])
#                     list8.sort(reverse=True)
#                     # print(f'Format ID:{f['format_id']},TBR:{f['tbr']}K,Size:{filesize},Resolution:{f['resolution']}')
#                 elif 2401<=int(f.get('resolution').split('x')[-1]):
#                     list9.append(f['tbr'])
#                     list9.sort(reverse=True)
#                     # print(f'Format ID:{f['format_id']},TBR:{f['tbr']}K,Size:{filesize},Resolution:{f['resolution']}')

#                 # print(filesize)
#                 # print(f.keys())
#         total_list=[list1,list2,list3,list4,list5,list6,list7,list8,list9]
#         final_list=[f for f in total_list if len(f)>0]
#         # # print(len(final_list))
#         # print(len(total_list))
#         trimmed_list=total_list[:len(final_list)]
#         # print(len(trimmed_list))
#         for list in trimmed_list:
#             for f in formats:
#              if list[0]==f['tbr']:
#                 filesize=math.ceil((f['tbr']*info['duration'])/(8*1024))
#                 if 100<=int(f.get('resolution').split('x')[-1])<=160:
#                         dict1={}
#                         dict1.update({'Size':filesize,'Format_id':f['format_id'],'TBR':f['tbr'],'Resolution':f.get('resolution').split('x')[-1]})
#                         data_list.append(dict1)
                    
                
                    
#                 elif 161<=int(f.get('resolution').split('x')[-1])<=260:
#                     dict2={}
#                     dict2.update({'Size':filesize,'Format_id':f['format_id'],'TBR':f['tbr'],'Resolution':f.get('resolution').split('x')[-1]})
#                     data_list.append(dict2)
                    
                
                    
#                 elif 261<=int(f.get('resolution').split('x')[-1])<=400:
#                     dict3={}
#                     dict3.update({'Size':filesize,'Format_id':f['format_id'],'TBR':f['tbr'],'Resolution':f.get('resolution').split('x')[-1]})
#                     data_list.append(dict3)
                    
                
                    
#                 elif 401<=int(f.get('resolution').split('x')[-1])<=540:
#                     dict4={}
#                     dict4.update({'Size':filesize,'Format_id':f['format_id'],'TBR':f['tbr'],'Resolution':f.get('resolution').split('x')[-1]})
#                     data_list.append(dict4)
                    
                
                    
#                 elif 541<=int(f.get('resolution').split('x')[-1])<=800:
#                     dict5={}
#                     dict5.update({'Size':filesize,'Format_id':f['format_id'],'TBR':f['tbr'],'Resolution':f.get('resolution').split('x')[-1]})
#                     data_list.append(dict5)
                    
                
                    
#                 elif 801<=int(f.get('resolution').split('x')[-1])<=1200:
#                     dict6={}
#                     dict6.update({'Size':filesize,'Format_id':f['format_id'],'TBR':f['tbr'],'Resolution':f.get('resolution').split('x')[-1]})
#                     data_list.append(dict6)
                    
                
                    
#                 elif 1201<=int(f.get('resolution').split('x')[-1])<=1600:
#                     dict7={}
#                     dict7.update({'Size':filesize,'Format_id':f['format_id'],'TBR':f['tbr'],'Resolution':f.get('resolution').split('x')[-1]})
#                     data_list.append(dict7)
                    
                
                    
#                 elif 1601<=int(f.get('resolution').split('x')[-1])<=2400:
#                     dict8={}
#                     dict8.update({'Size':filesize,'Format_id':f['format_id'],'TBR':f['tbr'],'Resolution':f.get('resolution').split('x')[-1]})
#                     data_list.append(dict8)
                    
                
                    
#                 elif 2401<=int(f.get('resolution').split('x')[-1]):
#                     dict9={}
#                     dict9.update({'Size':filesize,'Format_id':f['format_id'],'TBR':f['tbr'],'Resolution':f.get('resolution').split('x')[-1]})
#                     data_list.append(dict9)
                    
                
                    
#         # print(data_list[0]) 
#         # print(len(data_list))  
#         return data_list       # print(f['format_id'],f['resolution'],f['tbr'])
#         # print(formats)
# if __name__=='__main__':
#     data_formats(url,ydl_opts)
import yt_dlp
import sys
import math
sys.stdout.reconfigure(encoding='Utf-8')

def data_formats(link,path):
 ydl_opts={
        'outtmpl':f'{path}/%(title)s.%(ext)s',
        'noplaylist':True,
        'overwrites':True,
    }
 with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    data=[]
    lists=[[] for _ in range(9)]
    # print(lists)
    info=ydl.extract_info(link,download=False)
    formats=info.get('formats',[])
    audio=[f for f in formats if f.get('ext')=='m4a']
    audio_list=[]
    for a in audio:
        audio_list.append(a.get('tbr'))
        audio_list.sort(reverse=True)
    # print(audio_list)
    # for f in formats:
    #     if f.get('ext')=='m4a':

    for f in formats:
        if f.get('tbr') is not None:
            file_size=math.ceil((f.get('tbr')*info.get('duration'))/(8*1024))
        if f.get('tbr')==audio_list[0]:
            dictaudio={}
            dictaudio.update({'ID':f.get('format_id'), 'Resolution':f.get('resolution').split('x')[-1], 'Size':file_size})
            # print(f'Id:{f.get('format_id')},Size:{file_size},Resolution:{f.get('resolution')}')
        if f.get('ext')=='mp4' and f.get('protocol')=='https' and f.get('audio_channels')==None and not f.get('vcodec').startswith('av01'):
            pixels=int(f.get('resolution').split('x')[-1])
            print(f.get('vcodec'))
            print(f.get('format_note'))
            if int(f.get('format_note').replace('p',''))==144:
                lists[0].append(f.get('tbr'))
                lists[0].sort(reverse=True)
            elif int(f.get('format_note').replace('p',''))==240:
                lists[1].append(f.get('tbr'))
                lists[1].sort(reverse=True)
            elif int(f.get('format_note').replace('p',''))==360:
                lists[2].append(f.get('tbr'))
                lists[2].sort(reverse=True)
            elif int(f.get('format_note').replace('p',''))==480:
                lists[3].append(f.get('tbr'))
                lists[3].sort(reverse=True)
            elif int(f.get('format_note').replace('p',''))==720:
                lists[4].append(f.get('tbr'))
                lists[4].sort(reverse=True)
            elif int(f.get('format_note').replace('p',''))==1080:
                lists[5].append(f.get('tbr'))
                lists[5].sort(reverse=True)
            elif int(f.get('format_note').replace('p',''))==1440:
                lists[6].append(f.get('tbr'))
                lists[6].sort(reverse=True)
            elif int(f.get('format_note').replace('p',''))==2160:
                lists[7].append(f.get('tbr'))
                lists[7].sort(reverse=True)
            elif int(f.get('format_note').replace('p',''))==4320:
                lists[8].append(f.get('tbr'))
                lists[8].sort(reverse=True)
        # for i in range(9):
        #     if lists[i] and f.get('tbr')==(lists[i])[0]:
        #         print(f'Id:{f.get('format_id')}; Resolution:{pixels}px')
        # for i in range(9):
        # if lists[0] and f.get('tbr')==(lists[0])[0]:
        #         print(f'Id:{f.get('format_id')}; Resolution:{pixels}px')
    # for i in range(9):
    #     print(lists[i])
    lists2=[]
    for l in lists:
        if len(l)>0:
            lists2.append(l[0])
    # print(lists2)
    length=0
    for l in lists:
        if len(l)>0:
            length+=1
    # print(length)
    # for i in range(length+1):
    #     print(i)
    
    x=0
    dicts=[{} for _ in range(length)]
    # print(dicts)
    for f in formats:
        
        for l in lists2:

            if f.get('tbr')==l and f.get('ext')=='mp4' :
                file_size=math.ceil((f.get('tbr')*info.get('duration'))/(8*1024))
                # print(f'Id:{f.get('format_id')}; Resolution:{f.get('resolution').split('x')[-1]}px')
                # break
                print(f'Id:{f.get('format_id')},Size:{file_size},Resolution:{f.get('resolution')}')
                print(f.get('format_note'))
                dicts[x].update({'ID':f.get('format_id'), 'Resolution':f.get('format_note').replace('p',''), 'Size':file_size})
                # if f.get('ext')=='mp4' and f.get('protocol')=='https' and f.get('audio_channels')==None:
                    # pixels=int(f.get('resolution').split('x')[-1])
                    # if 100<=pixels<160:
                    #     dicts[x].update({'ID':f.get('format_id'), 'Resolution':f.get('resolution').split('x')[-1], 'Size':file_size})
                    #     dicts[x].update({'Resolution':144})

                    # elif 161<=pixels<260:
                    #     dicts[x].update({'ID':f.get('format_id'), 'Resolution':f.get('resolution').split('x')[-1], 'Size':file_size})
                    #     dicts[x].update({'Resolution':240})

                    # elif 261<=pixels<400:
                    #     dicts[x].update({'ID':f.get('format_id'), 'Resolution':f.get('resolution').split('x')[-1], 'Size':file_size})
                    #     dicts[x].update({'Resolution':360})

                    # elif 401<=pixels<540:
                    #     dicts[x].update({'ID':f.get('format_id'), 'Resolution':f.get('resolution').split('x')[-1], 'Size':file_size})
                    #     dicts[x].update({'Resolution':480})

                    # elif 541<=pixels<800:
                    #     dicts[x].update({'ID':f.get('format_id'), 'Resolution':f.get('resolution').split('x')[-1], 'Size':file_size})
                    #     dicts[x].update({'Resolution':720})

                    # elif 801<=pixels<1200:
                    #     dicts[x].update({'ID':f.get('format_id'), 'Resolution':f.get('resolution').split('x')[-1], 'Size':file_size})
                    #     dicts[x].update({'Resolution':1080})

                    # elif 1201<=pixels<1600:
                    #     dicts[x].update({'ID':f.get('format_id'), 'Resolution':f.get('resolution').split('x')[-1], 'Size':file_size})
                    #     dicts[x].update({'Resolution':1440})

                    # elif 1601<=pixels<2400:
                    #     dicts[x].update({'ID':f.get('format_id'), 'Resolution':f.get('resolution').split('x')[-1], 'Size':file_size})
                    #     dicts[x].update({'Resolution':2160})

                    # elif 2401<=pixels:
                    #     dicts[x].update({'ID':f.get('format_id'), 'Resolution':f.get('resolution').split('x')[-1], 'Size':file_size})
                    #     dicts[x].update({'Resolution':4320})


                x+=1
    # print(x)
    # dicts.insert(0,dictaudio)                
    # print(dicts)
    return dicts,dictaudio
    # for f in formats:
    #     if f.get('tbr') is not None:
    #         if f.get('ext')=='mp4':
# url='https://www.youtube.com/watch?v=UvoVdDHloz0'
# print(data_formats(url,'D:\YTDLP'))
# path='D:/YTDLP'
# dicts,dictaudio=data_formats(url,path)
# print(dicts)
# print(dictaudio)