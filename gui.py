import function
import FreeSimpleGUI as sg

label = sg.Text("Type a To-do")
input_box =sg.InputText(tooltip="Enter a To-do")
add_button = sg.Button("Add")


window = sg.Window("My to-do App",layout=[[label,input_box,add_button]])
window.read()
window.close()




