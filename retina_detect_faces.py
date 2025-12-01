import os
import json
from retinaface import RetinaFace
from tqdm import tqdm
from config import FRAME_DIR, DETECTION_DIR


def detect_faces_retina(img_path):
    """返回格式化后的人脸框列表"""
    faces = RetinaFace.detect_faces(
        img_path,
        threshold=0.45,         # 小脸友好阈值
        #model='mobilenet',      
# 课堂场景更适合，因pip 版 retina-face 的 detect_faces 内部 model 参数不是 “模型名字”，而是“模型对象”
#在 batch 调用中，因为 'mobilenet' 是字符串，模型初始化逻辑错误，导致后面 model(im_tensor) 等价于 'mobilenet'(tensor)，就会报：
#TypeError: 'str' object is not callable
        allow_upscaling=True
    )

    results = []
    if isinstance(faces, dict):
        for key in faces.keys():
            fa = faces[key]["facial_area"]   # [x1,y1,x2,y2]
            x1, y1, x2, y2 = fa
            results.append({
                "box": {
                    "x": int(x1),
                    "y": int(y1),
                    "width": int(x2 - x1),
                    "height": int(y2 - y1)
                },
                "score": float(faces[key]["score"])
            })

    return results


def main():
    os.makedirs(DETECTION_DIR, exist_ok=True)

    frames = sorted(os.listdir(FRAME_DIR))
    print(f"共 {len(frames)} 张帧，开始 RetinaFace 检测…")

    for frame_name in tqdm(frames):
        img_path = os.path.join(FRAME_DIR, frame_name)
        out_path = os.path.join(DETECTION_DIR, frame_name.replace(".jpg", ".json"))

        faces = detect_faces_retina(img_path)

        with open(out_path, "w", encoding="utf-8") as f:
            json.dump({"faces": faces}, f, indent=4, ensure_ascii=False)

    print("➡️ 批量检测完成！检测结果已输出到 detections/")


if __name__ == "__main__":
    main()
