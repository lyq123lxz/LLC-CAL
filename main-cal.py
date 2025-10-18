#学习：1.用pyside6 创建gui图形化界面；2.用鼠标操作界面；3.显示GUI界面；4.在类中编写子函数及调用子函数
import sys
# 根据你安装的是 PySide6 还是 PyQt6 选择导入
from PySide6.QtWidgets import QApplication, QMainWindow # 或 from PyQt6.QtWidgets import QApplication, QMainWindow

# 从你生成的 mainui.py 文件中导入 UI 类
# 如果你的 .ui 文件叫做 mainui.ui，生成的文件就是 mainui.py，类名可能是 Ui_MainWindow
from mainui import Ui_MainWindow
from sub import *


# 定义你的主窗口类
# 这个类同时继承 PySide6/PyQt6 的主窗口类 (QMainWindow) 和 生成的 UI 类 (Ui_MainWindow)
class MyMainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        # 调用父类 QMainWindow 的初始化方法
        super().__init__()

        # 调用从 .ui 文件生成的 Ui_MainWindow 类中的 setupUi 方法
        # 这个方法会自动创建你在 Designer 中放置的所有控件，并设置它们的属性和布局
        self.setupUi(self)

        # --- 在这里添加你的自定义设置和逻辑（下一步会详细说明）---
        self.setWindowTitle("我的第一个 PySide6 应用") # 可以覆盖 Designer 中设置的窗口标题
        self.label.setText("")
    #展示按钮1单击鼠标，调用加法函数----调用子函数
        self.pushButton_1.clicked.connect(self.on_pushButton_1_clicked)
    # 展示按钮2单击鼠标，调用减法函数----调用子函数
        self.pushButton_2.clicked.connect(self.on_pushButton_2_clicked)
    # 展示按钮3单击鼠标，调用乘法函数----调用子函数
        self.pushButton_3.clicked.connect(self.on_pushButton_3_clicked)
    # 展示按钮2单击鼠标，调用除法函数----调用子函数
        self.pushButton_4.clicked.connect(self.on_pushButton_4_clicked)
    #调用加法
    def on_pushButton_1_clicked(self):
        n1=self.textEdit1.toPlainText()
        n2=self.textEdit2.toPlainText()
        self.label.setText("+")
        self.textEdit3.setText(str(add(n1, n2)) )

    # 调用减法
    def on_pushButton_2_clicked(self):
        n1=self.textEdit1.toPlainText()
        n2=self.textEdit2.toPlainText()
        self.label.setText("-")
        self.textEdit3.setText(str(reduce(n1, n2)) )

    # 调用乘法
    def on_pushButton_3_clicked(self):
        n1 = self.textEdit1.toPlainText()
        n2 = self.textEdit2.toPlainText()
        self.label.setText("x")
        self.textEdit3.setText(str(mult(n1, n2)))

 # 调用除法
    def on_pushButton_4_clicked(self):
        n1=self.textEdit1.toPlainText()
        n2=self.textEdit2.toPlainText()
        self.label.setText("/")
        self.textEdit3.setText(str(div(n1, n2)) )





# 这是运行应用程序的标准入口点
if __name__ == "__main__":
    # 1. 创建 QApplication 实例
    # 所有 PySide6/PyQt6 应用都必须有一个 QApplication 对象
    app = QApplication(sys.argv) # 传递命令行参数

    # 2. 创建你的主窗口实例
    main_window = MyMainWindow()

    # 3. 显示窗口
    main_window.show()

    # 4. 启动应用程序的事件循环
    # 程序会在这里暂停执行，等待用户交互或系统事件，直到窗口被关闭
    # sys.exit(app.exec()) 是标准做法，确保程序以合适的退出码结束
    sys.exit(app.exec())
