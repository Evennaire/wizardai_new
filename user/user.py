import os
import sys
import pyaudio
from PyQt5 import QtCore, QtWebSockets, QtNetwork, QtGui, QtWidgets, Qt

import faulthandler
faulthandler.enable()

from scripts import task4_run, task_file, run_dir
sys.path.append("..") 
from utils import VoiceRecorder, VoicePlayer


class Dialog_1(QtWidgets.QDialog):
    signal = QtCore.pyqtSignal(int)

    def __init__(self,parent=None):
        super(Dialog_1, self).__init__(parent)
        self.parent = parent
        self.build()
    
    def build(self):
        self.setWindowTitle("Dialog_1")
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        self.resize(int(desktop_size.width()*0.3), int(desktop_size.height()*0.3))
        layout = QtWidgets.QVBoxLayout()

        question = QtWidgets.QHBoxLayout()
        panel = QtWidgets.QLabel()
        panel.setText("您是否需要在下述路径下进行以下操作？")
        question.addWidget(panel)
        layout.addLayout(question)

        picture = QtWidgets.QVBoxLayout()
        pic = QtWidgets.QLabel()
        pic.setPixmap(QtGui.QPixmap("../image/1.png"))
        pic.setScaledContents(True)
        picture.addWidget(pic)
        layout.addLayout(picture)

        # 是否要增加是否选项？
        layout_confirm = QtWidgets.QHBoxLayout()
        self.okBtn=QtWidgets.QPushButton("是")
        self.cancelBtn=QtWidgets.QPushButton("否")
        #绑定事件
        self.okBtn.clicked.connect(self.ok)
        self.cancelBtn.clicked.connect(self.cancel)
        layout_confirm.addWidget(self.okBtn)
        layout_confirm.addWidget(self.cancelBtn)
        layout.addLayout(layout_confirm)

        self.setLayout(layout)
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        size = self.geometry()
        #self.move(int(desktop_size.width() - size.width()),0)

    def ok(self):
        result = 0
        self.signal.emit(result)
        self.close()
        
    def cancel(self):
        result = 1
        self.signal.emit(result)
        self.close()
    
    def closeEvent(self, event):
        self.parent.dialog_flag = 0


        
class Dialog_2(QtWidgets.QDialog):
    signal = QtCore.pyqtSignal(int)

    def __init__(self,parent=None):
        super(Dialog_2, self).__init__(parent)
        self.parent = parent
        self.build()
    
    def build(self):
        self.setWindowTitle("Dialog_2")
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        self.resize(int(desktop_size.width()*0.3), int(desktop_size.height()*0.3))
        layout = QtWidgets.QVBoxLayout()

        question = QtWidgets.QHBoxLayout()
        panel = QtWidgets.QLabel()
        panel.setText("您是否需要在下述路径下进行以下操作？")
        question.addWidget(panel)
        layout.addLayout(question)

        picture = QtWidgets.QVBoxLayout()
        pic1 = QtWidgets.QLabel()
        pic1.setPixmap(QtGui.QPixmap("../image/2.png"))
        pic1.setScaledContents(True)
        picture.addWidget(pic1)
        pic2 = QtWidgets.QLabel()
        pic2.setPixmap(QtGui.QPixmap("../image/2_2.png"))
        pic2.setScaledContents(True)
        picture.addWidget(pic2)
        layout.addLayout(picture)

        # 是否要增加是否选项？
        layout_confirm = QtWidgets.QHBoxLayout()
        self.okBtn=QtWidgets.QPushButton("是")
        self.cancelBtn=QtWidgets.QPushButton("否")
        #绑定事件
        self.okBtn.clicked.connect(self.ok)
        self.cancelBtn.clicked.connect(self.cancel)
        layout_confirm.addWidget(self.okBtn)
        layout_confirm.addWidget(self.cancelBtn)
        layout.addLayout(layout_confirm)

        self.setLayout(layout)
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        size = self.geometry()
        #self.move(int(desktop_size.width() - size.width()),0)

    def ok(self):
        result = 0
        self.signal.emit(result)
        self.close()
        
    def cancel(self):
        result = 1
        self.signal.emit(result)
        self.close()
    
    def closeEvent(self, event):
        self.parent.dialog_flag = 0


class Dialog_3(QtWidgets.QDialog):
    signal = QtCore.pyqtSignal(int)

    def __init__(self,parent=None):
        super(Dialog_3, self).__init__(parent)
        self.parent = parent
        self.build()
    
    def build(self):
        self.setWindowTitle("Dialog_3")
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        self.resize(int(desktop_size.width()*0.3), int(desktop_size.height()*0.3))
        layout = QtWidgets.QVBoxLayout()

        question = QtWidgets.QHBoxLayout()
        panel = QtWidgets.QLabel()
        panel.setText("您是否需要在下述路径下进行以下操作？")
        question.addWidget(panel)
        layout.addLayout(question)

        picture = QtWidgets.QVBoxLayout()
        pic1 = QtWidgets.QLabel()
        pic1.setPixmap(QtGui.QPixmap("../image/3.png"))
        pic1.setScaledContents(True)
        picture.addWidget(pic1)
        pic2 = QtWidgets.QLabel()
        pic2.setPixmap(QtGui.QPixmap("../image/3_2.png"))
        pic2.setScaledContents(True)
        picture.addWidget(pic2)
        layout.addLayout(picture)

        # 是否要增加是否选项？
        layout_confirm = QtWidgets.QHBoxLayout()
        self.okBtn=QtWidgets.QPushButton("是")
        self.cancelBtn=QtWidgets.QPushButton("否")
        #绑定事件
        self.okBtn.clicked.connect(self.ok)
        self.cancelBtn.clicked.connect(self.cancel)
        layout_confirm.addWidget(self.okBtn)
        layout_confirm.addWidget(self.cancelBtn)
        layout.addLayout(layout_confirm)

        self.setLayout(layout)
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        size = self.geometry()
        #self.move(int(desktop_size.width() - size.width()),0)

    def ok(self):
        result = 0
        self.signal.emit(result)
        self.close()
        
    def cancel(self):
        result = 1
        self.signal.emit(result)
        self.close()

    def closeEvent(self, event):
        self.parent.dialog_flag = 0


class Dialog_4(QtWidgets.QDialog):
    signal = QtCore.pyqtSignal(int)

    def __init__(self,parent=None):
        super(Dialog_4, self).__init__(parent)
        self.parent = parent
        self.build()

    def build(self):
        self.setWindowTitle("Dialog_4")
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        self.resize(int(desktop_size.width()*0.3), int(desktop_size.height()*0.15))
        layout = QtWidgets.QVBoxLayout()

        question = QtWidgets.QHBoxLayout()
        panel = QtWidgets.QLabel()
        panel.setText("您希望在下述路径下进行哪一种操作？")
        question.addWidget(panel)
        layout.addLayout(question)

        picture = QtWidgets.QVBoxLayout()
        pic = QtWidgets.QLabel()
        pic.setPixmap(QtGui.QPixmap("../image/4.png"))
        pic.setScaledContents(True)
        picture.addWidget(pic)
        layout.addLayout(picture)

        # question = QtWidgets.QHBoxLayout()
        # panel = QtWidgets.QLabel()
        # panel.setText("您是否希望将“图片”文件夹中的以下格式的文件更改为png格式？")
        # question.addWidget(panel)
        # layout.addLayout(question)

        # #choice = QtWidgets.QHBoxLayout()
        # self.btn1 = QtWidgets.QRadioButton('jpg和jpeg')
        # #默认选中btn1
        # self.btn1.setChecked(True)
        # #toggled信号与槽函数绑定
        # self.btn1.toggled.connect(lambda :self.btnstate(self.btn1))
        # layout.addWidget(self.btn1)

        # self.btn2 = QtWidgets.QRadioButton('仅jpeg')
        # self.btn2.toggled.connect(lambda: self.btnstate(self.btn2))
        # layout.addWidget(self.btn2)

        layout_confirm = QtWidgets.QHBoxLayout()
        self.okBtn=QtWidgets.QPushButton("确定")
        self.cancelBtn=QtWidgets.QPushButton("取消")
        #绑定事件
        self.okBtn.clicked.connect(self.ok)
        self.cancelBtn.clicked.connect(self.cancel)
        layout_confirm.addWidget(self.okBtn)
        layout_confirm.addWidget(self.cancelBtn)
        layout.addLayout(layout_confirm)

        self.setLayout(layout)
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        size = self.geometry()
        #self.move(int(desktop_size.width() - size.width()),0)

    # def btnstate(self,btn):
    #     return 
                
    def ok(self, result):
        # if self.btn1.isChecked() == True:
        #     result = 0
        # elif self.btn2.isChecked() == True:
        #     result = 1
        # else:
        #     result = -1
        # self.signal.emit(result)
        self.close()
        
    def cancel(self):
        result = -1
        self.signal.emit(result)
        self.close()
    
    def closeEvent(self, event):
        self.parent.dialog_flag = 0


class Dialog_5(QtWidgets.QDialog):
    signal = QtCore.pyqtSignal(int)

    def __init__(self,parent=None):
        super(Dialog_5, self).__init__(parent)
        self.parent = parent
        self.build()
    
    def build(self):
        self.setWindowTitle("Dialog_5")
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        self.resize(int(desktop_size.width()*0.3), int(desktop_size.height()*0.3))
        layout = QtWidgets.QVBoxLayout()

        question = QtWidgets.QHBoxLayout()
        panel = QtWidgets.QLabel()
        panel.setText("您是否需要在下述路径下进行以下操作？")
        question.addWidget(panel)
        layout.addLayout(question)

        picture = QtWidgets.QVBoxLayout()
        pic = QtWidgets.QLabel()
        pic.setPixmap(QtGui.QPixmap("../image/task5.png"))
        pic.setScaledContents(True)
        picture.addWidget(pic)
        layout.addLayout(picture)

        # 是否要增加是否选项？
        layout_confirm = QtWidgets.QHBoxLayout()
        self.okBtn=QtWidgets.QPushButton("是")
        self.cancelBtn=QtWidgets.QPushButton("否")
        #绑定事件
        self.okBtn.clicked.connect(self.ok)
        self.cancelBtn.clicked.connect(self.cancel)
        layout_confirm.addWidget(self.okBtn)
        layout_confirm.addWidget(self.cancelBtn)
        layout.addLayout(layout_confirm)

        self.setLayout(layout)
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        size = self.geometry()
        #self.move(int(desktop_size.width() - size.width()),0)
        

    def ok(self):
        result = 0
        self.signal.emit(result)
        self.close()
        
    def cancel(self):
        result = 1
        self.signal.emit(result)
        self.close()
    
    def closeEvent(self, event):
        self.parent.dialog_flag = 0


class Dialog_6(QtWidgets.QDialog):
    signal = QtCore.pyqtSignal(int)

    def __init__(self,parent=None):
        super(Dialog_6, self).__init__(parent)
        self.parent = parent
        self.build()
    
    def build(self):
        self.setWindowTitle("Dialog_6")
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        self.resize(int(desktop_size.width()*0.3), int(desktop_size.height()*0.3))
        layout = QtWidgets.QVBoxLayout()

        question = QtWidgets.QHBoxLayout()
        panel = QtWidgets.QLabel()
        panel.setText("您是否需要在下述文件中进行以下操作？")
        question.addWidget(panel)
        layout.addLayout(question)

        picture = QtWidgets.QVBoxLayout()
        pic = QtWidgets.QLabel()
        pic.setPixmap(QtGui.QPixmap("../image/6.png"))
        pic.setScaledContents(True)
        picture.addWidget(pic)
        layout.addLayout(picture)

        # 是否要增加是否选项？
        layout_confirm = QtWidgets.QHBoxLayout()
        self.okBtn=QtWidgets.QPushButton("是")
        self.cancelBtn=QtWidgets.QPushButton("否")
        #绑定事件
        self.okBtn.clicked.connect(self.ok)
        self.cancelBtn.clicked.connect(self.cancel)
        layout_confirm.addWidget(self.okBtn)
        layout_confirm.addWidget(self.cancelBtn)
        layout.addLayout(layout_confirm)

        self.setLayout(layout)
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        size = self.geometry()
        #self.move(int(desktop_size.width() - size.width()),0)

    def ok(self):
        result = 0
        self.signal.emit(result)
        self.close()
        
    def cancel(self):
        result = 1
        self.signal.emit(result)
        self.close()

    def closeEvent(self, event):
        self.parent.dialog_flag = 0

class Dialog_7(QtWidgets.QDialog):
    signal = QtCore.pyqtSignal(int,int,int)

    def __init__(self,parent=None):
        super(Dialog_7, self).__init__(parent)
        self.parent = parent
        self.build()
    
    def build(self):
        self.setWindowTitle("Dialog_7")
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        self.resize(int(desktop_size.width()*0.3), int(desktop_size.height()*0.3))
        layout = QtWidgets.QVBoxLayout()

        question = QtWidgets.QHBoxLayout()
        panel = QtWidgets.QLabel()
        panel.setText("您是否需要在下述文件中进行以下修改？")
        question.addWidget(panel)
        layout.addLayout(question)

        picture = QtWidgets.QVBoxLayout()
        pic = QtWidgets.QLabel()
        pic.setPixmap(QtGui.QPixmap("../image/7.png"))
        pic.setScaledContents(True)
        picture.addWidget(pic)
        layout.addLayout(picture)

        # question = QtWidgets.QHBoxLayout()
        # panel = QtWidgets.QLabel()
        # panel.setText("您是否希望按照以下参数修改word文档中正文部分的格式？")
        # question.addWidget(panel)
        # layout.addLayout(question)

        # typeface = QtWidgets.QVBoxLayout()
        # e1 = QtWidgets.QLabel()
        # e1.setText("")
        # panel_tf = QtWidgets.QLabel()
        # panel_tf.setText("字体")
        # self.cb_tf = QtWidgets.QComboBox()
        # self.cb_tf.addItems(['宋体','黑体','其它'])
        # self.cb_tf.currentIndexChanged.connect(self.selectionchange_tf)
        # typeface.addWidget(e1)
        # typeface.addWidget(panel_tf)
        # typeface.addWidget(self.cb_tf)
        # layout.addLayout(typeface)

        # typesize = QtWidgets.QVBoxLayout()
        # panel_ts = QtWidgets.QLabel()
        # panel_ts.setText("字号")
        # self.cb_ts = QtWidgets.QComboBox()
        # self.cb_ts.addItems(['三号','小三','四号','小四', '五号','小五'])
        # self.cb_ts.setCurrentIndex(4)
        # self.cb_ts.currentIndexChanged.connect(self.selectionchange_ts)
        # typeface.addWidget(panel_ts)
        # typeface.addWidget(self.cb_ts)
        # layout.addLayout(typesize)

        # linespacing = QtWidgets.QVBoxLayout()
        # panel_ls = QtWidgets.QLabel()
        # panel_ls.setText("行距")
        # self.cb_ls = QtWidgets.QComboBox()
        # self.cb_ls.addItems(['0.5','0.75','1.0','1.5', '2.0','3.0'])
        # self.cb_ls.setCurrentIndex(2)
        # self.cb_ls.currentIndexChanged.connect(self.selectionchange_ls)
        # typeface.addWidget(panel_ls)
        # typeface.addWidget(self.cb_ls)
        # layout.addLayout(linespacing)

        layout_confirm = QtWidgets.QHBoxLayout()
        self.okBtn=QtWidgets.QPushButton("确定")
        self.cancelBtn=QtWidgets.QPushButton("取消")
        #绑定事件
        self.okBtn.clicked.connect(self.ok)
        self.cancelBtn.clicked.connect(self.cancel)
        layout_confirm.addWidget(self.okBtn)
        layout_confirm.addWidget(self.cancelBtn)
        layout.addLayout(layout_confirm)

        self.setLayout(layout)
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        size = self.geometry()
        #self.move(int(desktop_size.width() - size.width()),0)

    
    def ok(self):
        # index_tf = self.cb_tf.currentIndex()
        # index_ts = self.cb_ts.currentIndex()
        # index_ls = self.cb_ls.currentIndex()
        
        # self.signal.emit(index_tf,index_ts,index_ls)
        self.close()
        
    def cancel(self):
        self.signal.emit(-1,-1,-1)
        self.close()

    # def selectionchange_tf(self,i):
    #     return self.cb_tf.currentIndex()
    
    # def selectionchange_ts(self,i):
    #     return self.cb_ts.currentIndex()

    # def selectionchange_ls(self,i):
    #     return self.cb_ls.currentIndex()

    def closeEvent(self, event):
        self.parent.dialog_flag = 0


class Dialog_8(QtWidgets.QDialog):
    signal = QtCore.pyqtSignal(int)

    def __init__(self,parent=None):
        super(Dialog_8, self).__init__(parent)
        self.parent = parent
        self.build()
    
    def build(self):
        self.setWindowTitle("Dialog_8")
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        self.resize(int(desktop_size.width()*0.3), int(desktop_size.height()*0.3))
        layout = QtWidgets.QVBoxLayout()

        question = QtWidgets.QHBoxLayout()
        panel = QtWidgets.QLabel()
        panel.setText("您是否需要在下述文件中进行以下操作？")
        question.addWidget(panel)
        layout.addLayout(question)

        picture = QtWidgets.QVBoxLayout()
        pic = QtWidgets.QLabel()
        pic.setPixmap(QtGui.QPixmap("../image/8.png"))
        pic.setScaledContents(True)
        picture.addWidget(pic)
        layout.addLayout(picture)

        # 是否要增加是否选项？
        layout_confirm = QtWidgets.QHBoxLayout()
        self.okBtn=QtWidgets.QPushButton("是")
        self.cancelBtn=QtWidgets.QPushButton("否")
        #绑定事件
        self.okBtn.clicked.connect(self.ok)
        self.cancelBtn.clicked.connect(self.cancel)
        layout_confirm.addWidget(self.okBtn)
        layout_confirm.addWidget(self.cancelBtn)
        layout.addLayout(layout_confirm)

        self.setLayout(layout)
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        size = self.geometry()
        #self.move(int(desktop_size.width() - size.width()),0)

    def ok(self):
        result = 0
        self.signal.emit(result)
        self.close()
        
    def cancel(self):
        result = 1
        self.signal.emit(result)
        self.close()
    
    def closeEvent(self, event):
        self.parent.dialog_flag = 0


class Dialog_9(QtWidgets.QDialog):
    signal = QtCore.pyqtSignal(int)

    def __init__(self,parent=None):
        super(Dialog_9, self).__init__(parent)
        self.parent = parent
        self.build()
    
    def build(self):
        self.setWindowTitle("Dialog_9")
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        self.resize(int(desktop_size.width()*0.3), int(desktop_size.height()*0.3))
        layout = QtWidgets.QVBoxLayout()

        question = QtWidgets.QHBoxLayout()
        panel = QtWidgets.QLabel()
        panel.setText("您是否需要在当前页面进行以下操作？")
        question.addWidget(panel)
        layout.addLayout(question)

        picture = QtWidgets.QVBoxLayout()
        pic = QtWidgets.QLabel()
        pic.setPixmap(QtGui.QPixmap("../image/9.png"))
        pic.setScaledContents(True)
        picture.addWidget(pic)
        layout.addLayout(picture)

        # 是否要增加是否选项？
        layout_confirm = QtWidgets.QHBoxLayout()
        self.okBtn=QtWidgets.QPushButton("是")
        self.cancelBtn=QtWidgets.QPushButton("否")
        #绑定事件
        self.okBtn.clicked.connect(self.ok)
        self.cancelBtn.clicked.connect(self.cancel)
        layout_confirm.addWidget(self.okBtn)
        layout_confirm.addWidget(self.cancelBtn)
        layout.addLayout(layout_confirm)

        self.setLayout(layout)
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        size = self.geometry()
        #self.move(int(desktop_size.width() - size.width()),0)

    def ok(self):
        result = 0
        self.signal.emit(result)
        self.close()
        
    def cancel(self):
        result = 1
        self.signal.emit(result)
        self.close()
    
    def closeEvent(self, event):
        self.parent.dialog_flag = 0




class MyClient():
    def __init__(self, name, ui):
        self.ui = ui
        self.client = QtWebSockets.QWebSocket(name,QtWebSockets.QWebSocketProtocol.Version13,None)
        self.client.error.connect(self.error)
        self.client.textMessageReceived.connect(self.receive_message)
        self.client.binaryMessageReceived.connect(self.receive_binary)
        self.client.stateChanged.connect(self.ui.connect_status)
    
    def connect(self, server_addr):
        self.client.open(QtCore.QUrl(f"ws://{server_addr}"))

    def disconnect(self):
        if self.client.state() == 3:
            self.client.close()


    def send_message(self, message):
        if self.client.state() == 3: #QtWebSockets.ConnectedState:
            self.client.sendTextMessage(message)
            return True
        return False
    
    def send_binary(self, binary):
        if self.client.state() == 3:
            self.client.sendBinaryMessage(QtCore.QByteArray(binary))
            return True
        return False

    def receive_message(self, message):
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self.ui)
        size = self.ui.geometry()
        width = int(desktop_size.width() - size.width())
        self.ui.showNormal()
        self.ui.setFocus()
        self.ui.activateWindow()
        self.ui.raise_()
        #self.ui.move(width, 0)    
        self.ui.receive_message(message)
            
    
    def receive_binary(self, message):
        self.ui.showNormal()
        self.ui.setFocus(True)
        self.ui.raise_()
        self.ui.activateWindow()
        width = self.ui.receive_binary(message)
        self.ui.move(width, 0)


    def error(self, error_code):
        print(f"ERROR: {error_code} {self.client.errorString()}")

    


class MainWindow_Client(QtWidgets.QMainWindow):
    def __init__(self, server_addr):    
        super(MainWindow_Client, self).__init__()
        self.setWindowTitle("Client")
        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        self.resize(int(desktop_size.width()*0.3), int(desktop_size.height()*0.3))
        # uic.loadUi("mainwindow.ui", self)
        self.client = MyClient("Client", self)
        self.show()
        self.build()
        self.dialog = None
        self.recorder = None
        self.dialog_flag = 0
        if server_addr:
            self.line_edit_ip.setText(server_addr)
            self.connect()

    def build(self):
        # central widget: widget
        widget = QtWidgets.QWidget()
        self.setCentralWidget(widget)
        layout = QtWidgets.QVBoxLayout()
        widget.setLayout(layout)

        # add layout
        layout_client = QtWidgets.QHBoxLayout()
        self.line_edit_ip = QtWidgets.QLineEdit()
        self.button_connect = QtWidgets.QPushButton("Connect to Server")
        self.button_connect.clicked.connect(self.connect)
        self.button_disconnect = QtWidgets.QPushButton("Disconnect")
        self.button_disconnect.clicked.connect(self.client.disconnect)
        layout_client.addWidget(self.line_edit_ip)
        layout_client.addWidget(self.button_connect)
        layout_client.addWidget(self.button_disconnect)
        layout.addLayout(layout_client)

        layout_info = QtWidgets.QHBoxLayout()
        self.label_connect = QtWidgets.QLabel("Disconnected")
        button_clear = QtWidgets.QPushButton("Clear Text")
        layout_info.addWidget(self.label_connect)
        layout_info.addWidget(button_clear)
        layout.addLayout(layout_info)

        self.text_edit = QtWidgets.QTextEdit()
        self.text_edit.setReadOnly(True)
        button_clear.clicked.connect(self.text_edit.clear)
        layout.addWidget(self.text_edit)

        layout_line = QtWidgets.QHBoxLayout()
        self.line_edit = QtWidgets.QLineEdit()
        self.line_edit.setClearButtonEnabled(True)
        button_send = QtWidgets.QPushButton("Send")
        button_send.clicked.connect(lambda: self.send_message("button"))
        self.button_send_voice = QtWidgets.QPushButton("")
        self.button_send_voice.setIcon(QtGui.QIcon("../image/voice1.png"))
        self.button_send_voice.clicked.connect(self.send_voice)
        layout_line.addWidget(self.line_edit)
        layout_line.addWidget(button_send)
        layout_line.addWidget(self.button_send_voice)
        layout.addLayout(layout_line)
        self.line_edit.returnPressed.connect(button_send.click)

        layout_send = QtWidgets.QHBoxLayout()
        button_yes = QtWidgets.QPushButton("是")
        button_yes.clicked.connect(lambda: self.send_message("是"))
        button_no = QtWidgets.QPushButton("否")
        button_no.clicked.connect(lambda: self.send_message("否"))
        layout_send.addWidget(button_yes)
        layout_send.addWidget(button_no)
        layout.addLayout(layout_send)

        layout_console = QtWidgets.QVBoxLayout()
        label_console = QtWidgets.QLabel("Console")
        # layout_console.addWidget(label_console)
        layout.addLayout(layout_console)

    def connect(self):
        if self.line_edit_ip.text() == "":
            QtWidgets.QMessageBox.critical(self, u'提示', u"请输入serverip:port")
        else:
            self.client.connect(self.line_edit_ip.text())

    def send_message(self, message=""):
        if message == "button":
            message = self.line_edit.text()
        if message == "":
            return
        if self.client.send_message(message):
            self.text_edit.append(f"{message}")
            cursor = self.text_edit.textCursor()
            textBlockFormat = cursor.blockFormat()
            textBlockFormat.setAlignment(QtCore.Qt.AlignRight)
            textBlockFormat.setLeftMargin(int(self.width()*0.3))
            textBlockFormat.setRightMargin(0)
            textBlockFormat.setTopMargin(3)
            textBlockFormat.setBottomMargin(3)
            cursor.mergeBlockFormat(textBlockFormat)
            self.text_edit.setTextCursor(cursor)

            self.line_edit.clear()

    def send_voice(self):
        if self.recorder: # voice recording end
            self.recorder.stop_record()
            bdata = self.recorder.get_frame()
            self.client.send_binary(bdata)
            del(self.recorder)
            self.recorder = None
            self.button_send_voice.setIcon(QtGui.QIcon("../image/voice1.png"))

            message = "（语音消息）"
            self.text_edit.append(f"{message}")
            cursor = self.text_edit.textCursor()
            textBlockFormat = cursor.blockFormat()
            textBlockFormat.setAlignment(QtCore.Qt.AlignRight)
            textBlockFormat.setRightMargin(0)
            textBlockFormat.setTopMargin(3)
            textBlockFormat.setBottomMargin(3)
            cursor.mergeBlockFormat(textBlockFormat)
            self.text_edit.setTextCursor(cursor)
        else: # voice recording start 
            self.recorder = VoiceRecorder()
            self.recorder.start_record()
            self.button_send_voice.setIcon(QtGui.QIcon("../image/voice2.png"))


    def receive_message(self, message):
        if message == "task1":
            if self.dialog_flag == 0:
                self.dialog_flag = 1
                self.dialog = Dialog_1(self)
                self.dialog.signal.connect(self.task1)
                self.dialog.exec_()
            else:
                self.dialog.raise_()
        if message == "task2":
            if self.dialog_flag == 0:
                self.dialog_flag = 1
                self.dialog = Dialog_2(self)
                self.dialog.signal.connect(self.task2)
                self.dialog.exec_()
            else:
                self.dialog.raise_()
        if message == "task3":
            if self.dialog_flag == 0:
                self.dialog_flag = 1
                self.dialog = Dialog_3(self)
                self.dialog.signal.connect(self.task3)
                self.dialog.exec_()
            else:
                self.dialog.raise_()
        if message == "task4":
            if self.dialog_flag == 0:
                self.dialog_flag = 1
                self.dialog = Dialog_4(self)
                self.dialog.signal.connect(self.task4)
                self.dialog.exec_()
            else:
                self.dialog.raise_()
        if message == "task5":
            if self.dialog_flag == 0:
                self.dialog_flag = 1
                self.dialog = Dialog_5(self)
                self.dialog.signal.connect(self.task5)
                self.dialog.exec_()
            else:
                self.dialog.raise_()
        if message == "task6":
            if self.dialog_flag == 0:
                self.dialog_flag = 1
                self.dialog = Dialog_6(self)
                self.dialog.signal.connect(self.task6)
                self.dialog.exec_()
            else:
                self.dialog.raise_()
        if message == "task7":
            if self.dialog_flag == 0:
                self.dialog_flag = 1
                self.dialog = Dialog_7(self)
                self.dialog.signal.connect(self.task7)
                self.dialog.exec_()
            else:
                self.dialog.raise_()
        if message == "task8":
            if self.dialog_flag == 0:
                self.dialog_flag = 1
                self.dialog = Dialog_8(self)
                self.dialog.signal.connect(self.task8)
                self.dialog.exec_()
            else:
                self.dialog.raise_()
        if message == "task9":
            if self.dialog_flag == 0:
                self.dialog_flag = 1
                self.dialog = Dialog_9(self)
                self.dialog.signal.connect(self.task9)
                self.dialog.exec_()
            else:
                self.dialog.raise_()
        elif message == "task4_run":
            task4_run()
        elif message == "task1_run":
            task1_run()
        else:
            self.text_edit.append(f"{message}")
            cursor = self.text_edit.textCursor()
            textBlockFormat = cursor.blockFormat()
            textBlockFormat.setAlignment(QtCore.Qt.AlignLeft)
            textBlockFormat.setRightMargin(int(self.width()*0.3))
            textBlockFormat.setLeftMargin(0)
            textBlockFormat.setTopMargin(3)
            textBlockFormat.setBottomMargin(3)
            cursor.mergeBlockFormat(textBlockFormat)
            self.text_edit.setTextCursor(cursor)


    def receive_binary(self, binary):
        if binary.startsWith(QtCore.QByteArray(1, 'v')):
            binary = binary[1:]
            message = "（语音消息）"
            self.text_edit.append(f"{message}")
            cursor = self.text_edit.textCursor()
            textBlockFormat = cursor.blockFormat()
            textBlockFormat.setAlignment(QtCore.Qt.AlignLeft)
            textBlockFormat.setLeftMargin(0)
            textBlockFormat.setTopMargin(3)
            textBlockFormat.setBottomMargin(3)
            cursor.mergeBlockFormat(textBlockFormat)
            self.text_edit.setTextCursor(cursor)
            
            if QtWidgets.QMessageBox.question(self, u'新语音消息', u"您有一条来自智能助手的语音消息。是否播放？", QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No, QtWidgets.QMessageBox.Yes) == QtWidgets.QMessageBox.Yes:
                player = VoicePlayer(binary)
                player.start()
        else:
            task_file(binary)



        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        size = self.geometry()
        return int(desktop_size.width() - size.width())
        

    def connect_status(self):
        if self.client.client.state() == 3:
            self.label_connect.setText("Connected")
            self.button_connect.setEnabled(False)
            self.button_disconnect.setEnabled(True)
        else:
            self.label_connect.setText("Disconnected")
            self.button_connect.setEnabled(True)
            self.button_disconnect.setEnabled(False)

    def closeEvent(self, event):
        self.client.disconnect()

    def task1(self, result):
        if result == 0:
            self.send_message("是")
        elif result == 1:
            self.send_message("否")

    def task2(self, result):
        if result == 0:
            self.send_message("是")
        elif result == 1:
            self.send_message("否")

    def task3(self, result):
        if result == 0:
            self.send_message("是")
        elif result == 1:
            self.send_message("否")

    def task4(self, result):
    #     if result == 0:
    #         self.send_message("jpg和jpeg")
    #     elif result == 1:
    #         self.send_message("仅jpeg")
    #     elif result == -1:
    #         self.send_message("取消")
        print("确定")

    def task5(self, result):
        if result == 0:
            # print(f"task 5 result: 是")
            self.send_message("是")
        elif result == 1:
            # print(f"task 5 result: 否")
            self.send_message("否")

    def task6(self, result):
        if result == 0:
            self.send_message("是")
        elif result == 1:
            self.send_message("否")
        
    def task7(self, result1, result2, result3):
        # list1 = {0 : "宋体", 1 : "黑体", 2 : "其它"}
        # list2 = {0 : "三号", 1 : "小三", 2 : "四号", 3 : "小四", 4 : "五号", 5 : "小五"}
        # list3 = {0 : "0.5", 1 : "0.75", 2 : "1.0", 3 : "1.5", 4 : "2.0", 5 : "3.0"}

        # if list1.get(result1,None) != -1:
        #     self.send_message(f"字体为{list1.get(result1,None)}，字号为{list2.get(result1,None)}，行距为{list3.get(result1,None)}")
        # else:
        #     print("取消")
        print("确定")

    def task8(self, result):
        if result == 0:
            self.send_message("是")
        elif result == 1:
            self.send_message("否")

    def task9(self, result):
        if result == 0:
            self.send_message("是")
        elif result == 1:
            self.send_message("否")



if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    app.setStyle("Fusion")

    server_addr = None
    if len(sys.argv) > 1:
        server_addr = sys.argv[1]

    window = MainWindow_Client(server_addr)
    app.exec_()

    print("Closing from UI")
    quit()