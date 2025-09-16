import tkinter as tk
from tkinter import messagebox
import requests  # 如果你要发送URL到网络或API
import os
from pytube import YouTube

# 项目根目录
project_root = os.path.dirname(os.path.abspath(__file__))

# 下载到当前目录的download文件夹里
download_path = os.path.join(project_root, "downloads")  # 项目根目录下的 downloads 文件夹

# YouTube 视频下载
def YoutubeVideoDownload():

    # 从输入框获取URL
    url = url_entry.get()
    if not url:
        messagebox.showwarning("提示", "请输入URL！")
        return

    # 获取视频
    video = YouTube(url)

    # 获取最高画质的视频流
    stream = video.streams.get_highest_resolution()

    try:
        stream.download(output_path=download_path)  # 指定下载目录
        print("下载成功！")
    except Exception as e:
        print("下载失败:", e)

# 创建窗口
root = tk.Tk()
# 窗口的名称
root.title("PyYouTube v1.0")

# 窗口最小大小
root.minsize(width=600, height=400)

# 标签
label = tk.Label(root, text="请输入URL:")
label.pack(pady=10)

# 输入框
url_entry = tk.Entry(root, width=50)
url_entry.pack(pady=5)

# 按钮
submit_btn = tk.Button(root, text="提交", command=YoutubeVideoDownload)
submit_btn.pack(pady=10)

# 挂起
root.mainloop()
