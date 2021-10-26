import os
import sys
import pyaudio
from PyQt5 import QtCore, QtWebSockets, QtNetwork, QtGui, QtWidgets, Qt

import faulthandler
faulthandler.enable()

from scripts import task4_run
sys.path.append("..") 
from utils import VoiceRecorder, VoicePlayer




class Dialog(QtWidgets.QDialog):
    def __init__(self,parent=None):
        super(Dialog, self).__init__(parent)
        self.build()
    
    def build(self):
        self.setWindowTitle("Dialog")
        #设置窗口的属性为ApplicationModal模态，用户只有关闭弹窗后，才能关闭主界面
        #self.setWindowModality(Qt.ApplicationModal)

        vbox=QtWidgets.QVBoxLayout()#纵向布局
        hbox=QtWidgets.QHBoxLayout()#横向布局
        panel=QtWidgets.QLabel()
        panel.setText("确定保存信息？")
        self.okBtn=QtWidgets.QPushButton("确定")
        self.cancelBtn=QtWidgets.QPushButton("取消")
        #绑定事件
        # self.okBtn.clicked.connect(self.ok)
        # self.cancelBtn.clicked.connect(self.cancel)

        hbox.addWidget(self.okBtn)
        hbox.addWidget(self.cancelBtn)

        vbox.addWidget(panel)
        vbox.addLayout(hbox)
        self.setLayout(vbox)
        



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

    def send_yes(self, message):
        if self.client.state() == 3: #QtWebSockets.ConnectedState:
            self.client.sendTextMessage(message)
            return True
        return False
    
    def send_no(self, message):
        if self.client.state() == 3: #QtWebSockets.ConnectedState:
            self.client.sendTextMessage(message)
            return True
        return False

    def receive_message(self, message):
        width = self.ui.receive_message(message)
        if width != None:
            self.ui.showNormal()
            self.ui.setFocus()
            self.ui.move(width, 0)
    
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
        self.recorder = None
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
        button_send.clicked.connect(self.send_message)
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
        button_yes.clicked.connect(self.send_yes)
        button_no = QtWidgets.QPushButton("否")
        button_no.clicked.connect(self.send_no)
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

    def send_message(self):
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

    def send_yes(self):
        message = "是"
        if message == "":
            return
        print("yes")
        if self.client.send_yes(message):
            self.text_edit.append(f"{message}")
            cursor = self.text_edit.textCursor()
            textBlockFormat = cursor.blockFormat()
            textBlockFormat.setAlignment(QtCore.Qt.AlignRight)
            textBlockFormat.setLeftMargin(int(self.width()*0.3))
            textBlockFormat.setRightMargin(0)
            textBlockFormat.setTopMargin(3)
            textBlockFormat.setBottomMargin(3)
            # textBlockFormat.setBackground(QtCore.Qt.cyan)
            cursor.mergeBlockFormat(textBlockFormat)
            self.text_edit.setTextCursor(cursor)
    
    def send_no(self):
        message = "否"
        if message == "":
            return
        print("no")
        if self.client.send_no(message):
            self.text_edit.append(f"{message}")
            cursor = self.text_edit.textCursor()
            textBlockFormat = cursor.blockFormat()
            textBlockFormat.setAlignment(QtCore.Qt.AlignRight)
            textBlockFormat.setLeftMargin(int(self.width()*0.3))
            textBlockFormat.setRightMargin(0)
            textBlockFormat.setTopMargin(3)
            textBlockFormat.setBottomMargin(3)
            # textBlockFormat.setBackground(QtCore.Qt.cyan)
            cursor.mergeBlockFormat(textBlockFormat)
            self.text_edit.setTextCursor(cursor)


    def receive_message(self, message):
        if message == "task4":
            dialog = Dialog()
            dialog.exec_()
            return None
        elif message == "task4_run":
            task4_run()
            return None
        elif message == "task1_run":
            task1_run()
            return None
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

        desktop_size = QtWidgets.QDesktopWidget().availableGeometry(self)
        size = self.geometry()
        return int(desktop_size.width() - size.width())

    def receive_binary(self, binary):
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