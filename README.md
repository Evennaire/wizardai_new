# Wizard AI

通信程序，支持互发消息、发语音

## Run

wizard：`wizard/`目录下运行`python3 wizard.py`

user：`user/`目录下运行`python3 user.py`

复制wizard界面ip和端口号到user界面，connect，显示连接成功即可。

## Installation

+ PyQt5
+ pyaudio

> **windows pyaudio安装**
>
> + Find the Python version and bit number (e.g. 3.7.3 and 64bit (AMD64))
>
>   ```
>   python --version
>   ```
>
> + Find the corresponding `.whl` file: [lfd.uci.edu/~gohlke/pythonlibs/#pyaudio](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio)
>
>   The number after `cp` is the version number and the number after `win` is the bit information
>
> + Download `.whl` file and pip install:
>
>   ```
>   pip install <filename>
>   ```

## Todo

- [x] 保存消息记录（到txt），便于之后分析实验数据
  (已完成保存文字聊天记录到txt，统一保存至log文件夹下)
- [x] 语音消息显示在聊天界面上（类似于微信语音消息）
- [x] [my]保存语音到log文件夹，给定编号（可以根据时间生成），在txt里显示对应的编号
- [x] [szh]（参数选择窗口）wizard界面增加一个按钮，点击后user界面显示弹窗，问“您是否需要将所有表格标题都改为以下格式？”，并给出格式的参数选择（默认仿宋，字号48，不加粗，可以设置成输入框或下拉选择框），点击确认后弹窗消失，发送参数选择给wizard
- [x] [szh]在user界面输入栏下面添加是、否选项卡，点击可以直接发送是或否
- [x] [szh]user窗口收到消息后窗口置顶，改变窗口位置到右上角（就好像在右上角弹出窗口一样）
- [ ] 初始位置调到右上角
- [ ] 文本输入框获得自动焦点
- [ ] [my]看一下怎么拿到浏览器当前网页（比如office online word和ppt）的html，并解析得到网页上所有对象和操作的信息（比如一个ppt可以生成一个元件树，每个元件拿到它的属性、位置等信息；如果用户选中一个元件，就得到这个操作的信息）
- [ ] [yyw]拿到windows excel、word数据

