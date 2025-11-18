from openai import OpenAI
from PyQt5.QtGui import *

def call(page,topic,description,purpose,callback=None):
    client = OpenAI(
    api_key='api_key',
    base_url="https://api.deepseek.com")

    response = client.chat.completions.create(
    model="deepseek-reasoner",
    messages=[
        {"role": "system", "content": "You could make ppt"},
        {"role": "user", "content": "我要求你设计一个ppt，一共有"+page+"页，每一页的内容用等于号=隔开，第一页必须是一个标题(就是主题名称)，最后一页是“感谢观看喵~”，除第一页封面和最后一页感谢外每一页最少字数为八十字，主题是"+topic+",主要内容为"+description+purpose+"(注意除了正文内容外不要生成其他文字,比如好的我将为你生成如果你有其他要求等文本,直接输出每一页的正文就行，不需要输出类似 标题：内容：这一类字样)"},
    ],
    stream=False
)
    result = response.choices[0].message.content
    if callback and callable(callback):
        callback(result)
    return result


