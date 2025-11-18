from pptx import Presentation
from pptx.util import Inches
from pptx.enum.text import MSO_AUTO_SIZE
from crawler import download_ppt_background


def init(t):
    #创建PPT
    prs = Presentation()
    list = t.split("=")
    download_ppt_background()
    image = 'image_path'

    #添加背景图片
    def picturing(img):
            slide_width = prs.slide_width
            slide_height = prs.slide_height
            pic = slide.shapes.add_picture(img,0,0,slide_width,slide_height)

    #添加标题
    def title(topic):
        slide = prs.slides[0]
        slide.shapes.title
        title_box = slide.shapes.title
        title_box.text = topic  


    #添加文本
    def text(wb):
        
        textbox = slide.shapes.add_textbox(
            left = Inches(1),
            top = Inches(1),
            width = Inches(5),
            height = Inches(5),                     
        )

        text_frame = textbox.text_frame
        text_frame.text = wb
        text_frame.word_wrap = True #自动换行
        text_frame.auto_size = MSO_AUTO_SIZE.SHAPE_TO_FIT_TEXT # 根据文字调整形状大小


    #添加幻灯片并使用方法
    for i in range(len(list)):  
        if i==0:
            title_layout = prs.slide_layouts[5]  
            slide = prs.slides.add_slide(title_layout)
            title(list[0])
        else:
            slide_layout = prs.slide_layouts[6]
            slide = prs.slides.add_slide(slide_layout)
            picturing(image)
            text(list[i])
        
    prs.save('file.pptx')
    print("生成完毕")
