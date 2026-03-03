from func import *
import tkinter as tk
import os
from tkinter import scrolledtext
from tkinter import messagebox
from tkinter import filedialog

#global variables
version = "v1.0"
name = "花緑青◂Ⓘ▸"
input=""

def convertRomaji():
	global input
	global txtHira
	global txtKata
	input = txtRom.get("1.0",tk.END).strip()
	print(input)
	res = convert(input)
	print(res)
	txtHira.config(state=tk.NORMAL)
	txtKata.config(state=tk.NORMAL)
	txtHira.delete("1.0","end")
	txtKata.delete("1.0","end")
	txtHira.insert("end",res[0])
	txtKata.insert("end",res[1])
	txtHira.config(state=tk.DISABLED)
	txtKata.config(state=tk.DISABLED)

def save():
	global txtHira
	global txtKata
	print("save")
	filePath=filedialog.asksaveasfilename(defaultextension=".txt",filetypes=[("Text Filse","*.txt"),("All Files","*.*")])
	if filePath:
		directory = os.path.dirname(filePath)
		fileName = os.path.dirname(filePath)
		fd = os.open(filePath,os.O_WRONLY | os.O_CREAT)
		content = "平假名：" + '\n' + txtHira.get("1.0",tk.END) + '\n' + "片假名：" + '\n' + txtKata.get("1.0",tk.END)
		os.write(fd,content.encode("utf-8"))
		os.close(fd)
	else:
		messagebox.showerror(title='错误', message='请选择正确的保存路径与合法的文件名！')

#main window initialize
mainWindow = tk.Tk()
mainWindow.geometry("720x400")
mainWindow.resizable(False, False)
mainWindow.title("罗马音转假名工具"+' '+version)
mainWindow.iconbitmap("icon.ico")

#widgets
lblRom = tk.Label(text='罗马音/Romaji：')
lblHira = tk.Label(text='平假名/Hirakana：')
lblKata = tk.Label(text='片假名/Katagana：')
txtRom = scrolledtext.ScrolledText(mainWindow, width=46, height=24)
txtHira = scrolledtext.ScrolledText(mainWindow, width=46, height=12)
txtKata = scrolledtext.ScrolledText(mainWindow, width=46, height=12)
txtHira.config(state=tk.DISABLED)
txtKata.config(state=tk.DISABLED)
btnConvert = tk.Button(mainWindow, text="转换", width=15, height=1, command=convertRomaji, compound="c")
btnSave = tk.Button(mainWindow, text="保存", width=15, height=1, command=save, compound="c")

#main window
lblRom.place(x=10,y=5,anchor='nw')
lblHira.place(x=365,y=10,anchor='nw')
lblKata.place(x=365,y=200,anchor='nw')
txtRom.place(x=10,y=30,anchor='nw')
txtHira.place(x=710,y=30,anchor='ne')
txtKata.place(x=710,y=390,anchor='se')
btnConvert.place(x=10,y=390,anchor='sw')
btnSave.place(x=220,y=390,anchor='sw')

#default
mainWindow.mainloop()