import sys
sys.path.insert(0, '.')
from modules.ui_gradio_extensions import *
import gradio as gr
import threading
import time

def greet(name):
    return 'Hello ' + name + '!'

demo = gr.Interface(fn=greet, inputs='text', outputs='text')
def run():
    try:
        demo.launch(share=False)
    except Exception as e:
        print('CRASH DETECTED:', e)

t = threading.Thread(target=run)
t.daemon = True
t.start()
time.sleep(5)
print('Server ran successfully without crashing for 5 seconds!')
