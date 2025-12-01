from retinaface import RetinaFace
import cv2

# 测试图像（你可以随便放一张 frame_000001.jpg）
img_path = "frames/frame_006000.jpg"

# 使用 RetinaFace 检测
faces = RetinaFace.detect_faces(img_path, threshold=0.5)

print("检测结果：")
print(faces)

# 可视化显示
img = cv2.imread(img_path)

if isinstance(faces, dict):
    for key in faces.keys():
        identity = faces[key]
        facial_area = identity["facial_area"]  # [x1, y1, x2, y2]

        x1, y1, x2, y2 = facial_area
        cv2.rectangle(img, (x1, y1), (x2, y2), (0,255,0), 2)

cv2.imshow("RetinaFace Detection", img)
cv2.waitKey(0)
cv2.namedWindow("RetinaFace Detection", cv2.WINDOW_NORMAL)
cv2.resizeWindow("RetinaFace Detection", 1280, 720)
