import ctypes
import time
musica = r'ex21.mp3'
ctypes.windll.winmm.mciSendStringW(f'open "{musica}"alias minha_musica',None,0,None)
ctypes.windll.winmm.mciSendStringW('play minha_musica',None,0,None)
print('tocando ... sem abrir o reprodutor!')
time.sleep(10)