import os
from PyQt5 import QtCore

run_dir = os.path.join(os.path.expanduser("~"), 'Desktop', "wizard实验-user-test")

def receive_file(filedir, binary):
    filename_len = ord(binary[1].decode()[0])
    filename = str(binary[2:2+filename_len].data(), 'utf-8')
    print("Received:", filename)

    binary = binary[2+filename_len:]
    file = open(os.path.join(filedir, filename), 'wb')
    file.write(binary)
    file.close()


def task_file(binary):
    if binary.startsWith(QtCore.QByteArray(1, '1')): # task1
        task1_dir = os.path.join(run_dir, "slides")
        receive_file(task1_dir, binary)
    elif binary.startsWith(QtCore.QByteArray(1, '2')): # task2
        task2_dir = os.path.join(run_dir, "papers")
        receive_file(task2_dir, binary)
    elif binary.startsWith(QtCore.QByteArray(1, '8')): # task8
        task8_dir = run_dir
        receive_file(task8_dir, binary)
    elif binary.startsWith(QtCore.QByteArray(1, '9')): # task9
        task9_dir = run_dir
        receive_file(task9_dir, binary)



def task4_run():
    #把pics文件夹下所有图片后缀改成jpg
    pic_dir = os.path.join(run_dir, "pics")
    for filename in os.listdir(pic_dir):
        filename_full = os.path.join(pic_dir, filename)
        os.rename(filename_full, filename_full.split(".")[0]+".jpg")