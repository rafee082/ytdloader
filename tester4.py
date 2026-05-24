# url='https://www.youtube.com/watch?v=-2RAq5o5pwc'
import yt_dlp 
import sys
sys.stdout.reconfigure(encoding='Utf-8')
with yt_dlp.YoutubeDL({'extract_flat':True}) as ydl:
    info=ydl.extract_info('ytsearch10:sargoshi song',download=False)
    # print(info)
    # print(info['entries'])
    for f in info['entries']:
        print(f'-----------------------\n{f.keys()}\n-----------------------')

    # with yt_dlp.YoutubeDL({'format':'137+140','overwrites':True}) as ydl:
    #     ydl.download([url])