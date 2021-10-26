import os

run_dir = os.path.join(os.path.expanduser("~"), 'Desktop', "wizard实验-test")
def task1_run():
    #把slides文件夹下所有ppt导出为pdf格式
    ppt_dir = os.path.join(run_dir, "slides")



def task4_run():
    #把pics文件夹下所有图片后缀改成jpg
    pic_dir = os.path.join(run_dir, "pics")
    for filename in os.listdir(pic_dir):
        filename_full = os.path.join(pic_dir, filename)
        os.rename(filename_full, filename_full.split(".")[0]+".jpg")