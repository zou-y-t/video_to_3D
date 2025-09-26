import cv2
# 打开AVI视频文件
video_path = "VID00011.AVI"
cap = cv2.VideoCapture(video_path)
# 检查视频是否成功打开
if not cap.isOpened():
   print("无法打开视频文件")
else:
   while True:
       # 逐帧读取视频
       ret, frame = cap.read()
       if not ret: # 视频结束或读取失败
           print("已到达视频结尾")
           break
       # 显示当前帧
       cv2.imshow('Frame', frame)
       # 按下'q'键退出播放
       if cv2.waitKey(30) & 0xFF == ord('q'):
           break
# 释放资源并关闭窗口
cap.release()
cv2.destroyAllWindows()