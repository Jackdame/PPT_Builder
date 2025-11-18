from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from api_calls import call
class MainWindow(QMainWindow):
    def __init__(self,api_callback=None):
        super().__init__()
        self.api_callback = api_callback
        self.setWindowTitle("PPT生成工具")
        self.setGeometry(300, 300, 800, 600)
        
        self.setStyleSheet("""
            QMainWindow {
                background-image: url(preview.jpg);
                background-repeat: no-repeat;
                background-position: center;
                background-size: cover;
            }
        """)
        
        # 创建中央部件
        central_widget = QWidget()
        central_widget.setStyleSheet("background-color: rgba(0, 0, 0, 0);")  # 透明背景
        self.setCentralWidget(central_widget)
        
        # 使用网格布局让组件更美观
        main_layout = QGridLayout(central_widget)
        main_layout.setContentsMargins(50, 50, 50, 50)
        main_layout.setVerticalSpacing(20)
        main_layout.setHorizontalSpacing(15)
        
        # 页数选择
        page_label = QLabel("页数:")
        page_label.setStyleSheet("color: black; font-weight: bold; font-size: 14px;")
        self.page_combo = QComboBox()
        self.page_combo.addItems([str(i) for i in range(1, 21)])
        self.page_combo.setStyleSheet("""
            QComboBox {
                background-color: rgba(255, 255, 255, 180);  /* 半透明背景 */
                color: black;
                border: 1px solid #ccc;
                border-radius: 5px;
                padding: 8px;
                min-width: 100px;
            }
            QComboBox QAbstractItemView {
                background-color: rgba(255, 255, 255, 220);
                selection-background-color: rgba(50, 150, 250, 180);
            }
        """)
        
        # 主题输入
        theme_label = QLabel("主题 (最多20字):")
        theme_label.setStyleSheet("color: black; font-weight: bold; font-size: 14px;")
        self.theme_input = QLineEdit()
        self.theme_input.setMaxLength(20)
        self.theme_input.setStyleSheet("""
            QLineEdit {
                background-color: rgba(255, 255, 255, 180);
                color: black;
                border: 1px solid #ccc;
                border-radius: 5px;
                padding: 10px;
            }
        """)
        
        # 内容输入
        content_label = QLabel("内容 (最多100字):")
        content_label.setStyleSheet("color: black; font-weight: bold; font-size: 14px;")
        self.content_input = QTextEdit()
        self.content_input.setMaximumHeight(150)
        self.content_input.setStyleSheet("""
            QTextEdit {
                background-color: rgba(255, 255, 255, 180);
                color: black;
                border: 1px solid #ccc;
                border-radius: 5px;
                padding: 10px;
            }
        """)
        
        # 目的输入
        purpose_label = QLabel("目的 (最多30字):")
        purpose_label.setStyleSheet("color: black; font-weight: bold; font-size: 14px;")
        self.purpose_input = QLineEdit()
        self.purpose_input.setMaxLength(30)
        self.purpose_input.setStyleSheet("""
            QLineEdit {
                background-color: rgba(255, 255, 255, 180);
                color: black;
                border: 1px solid #ccc;
                border-radius: 5px;
                padding: 10px;
            }
        """)
        
        # 提交按钮
        submit_btn = QPushButton("生成PPT")
        submit_btn.setFixedHeight(50)
        submit_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(50, 150, 250, 200);
                color: white;
                font-weight: bold;
                font-size: 16px;
                border-radius: 8px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: rgba(70, 170, 270, 220);
            }
            QPushButton:pressed {
                background-color: rgba(30, 130, 230, 180);
            }
        """)
        submit_btn.clicked.connect(self.submit)
        
        # 添加所有组件到布局
        main_layout.addWidget(page_label, 0, 0)
        main_layout.addWidget(self.page_combo, 0, 1)
        main_layout.addWidget(theme_label, 1, 0)
        main_layout.addWidget(self.theme_input, 1, 1)
        main_layout.addWidget(content_label, 2, 0)
        main_layout.addWidget(self.content_input, 2, 1)
        main_layout.addWidget(purpose_label, 3, 0)
        main_layout.addWidget(self.purpose_input, 3, 1)
        main_layout.addWidget(submit_btn, 4, 0, 1, 2)
        
        # 设置列比例，使第二列更宽
        main_layout.setColumnStretch(0, 1)
        main_layout.setColumnStretch(1, 2)
    
    def submit(self):
        # 获取输入数据
        page = self.page_combo.currentText()
        theme = self.theme_input.text()
        content = self.content_input.toPlainText()
        purpose = self.purpose_input.text()
        
        if not all([theme, content, purpose]):
            QMessageBox.warning(self, "Wrong", "要填满哦！")
            return

        msg = f"页数: {page}\n主题: {theme}\n内容: {content[:30]}...\n目的: {purpose}"
        QMessageBox.information(self, "Successed", f"正在为你生成中，请稍等哦...：\n\n{msg}")
        from api_calls import call
        call(page,theme,content,purpose,self.api_callback)



