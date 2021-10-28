import os
from PyQt5 import QtCore

run_dir = os.path.join(os.path.expanduser("~"), 'Desktop', "wizard实验-wizard")

def send_file(server, task_marker, filedir, filename):
    print("Send:", filename)
    head = QtCore.QByteArray(1, task_marker)
    filename_bdata = QtCore.QByteArray(filename.encode())
    filename_length = QtCore.QByteArray(1, chr(filename_bdata.size()))

    fullname = os.path.join(filedir, filename)
    file = open(fullname, 'rb')
    bdata = QtCore.QByteArray(file.read())
    bdata = head + filename_length + filename_bdata + bdata # head 1; filename_len 1; filename n; file content ...
    server.send_binary(bdata)
    file.close()


def task1_run(server):
    pdf_dir = os.path.join(run_dir, "slides-pdf")
    for filename in os.listdir(pdf_dir):
        if filename.endswith('.pdf'):
            send_file(server, '1', pdf_dir, filename)

def task2_run(server):
    pdf_dir = os.path.join(run_dir, "papers")
    for filename in os.listdir(pdf_dir):
        if filename.endswith('.pdf'):
            send_file(server, '2', pdf_dir, filename)

def task8_run(server):
    pdf_dir = os.path.join(run_dir, "task8")
    for filename in os.listdir(pdf_dir):
        if filename.endswith('.pptx'):
            send_file(server, '8', pdf_dir, filename)

def task9_run(server):
    pdf_dir = os.path.join(run_dir, "task9")
    for filename in os.listdir(pdf_dir):
        if filename.endswith('.pptx'):
            send_file(server, '9', pdf_dir, filename)
    
    