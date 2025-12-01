import os
import json
from PIL import Image
from tqdm import tqdm
from config import FRAME_DIR, DETECTION_DIR, FACE_DIR


def crop_face(frame_path, box, save_path):
    """根据 box 裁剪人脸并保存"""
    img = Image.open(frame_path)

    x = box["x"]
    y = box["y"]
    w = box["width"]
    h = box["height"]

    # 防止越界（非常重要）
    W, H = img.size
    x2 = min(x + w, W)
    y2 = min(y + h, H)
    x = max(0, x)
    y = max(0, y)

    face = img.crop((x, y, x2, y2))
    face.save(save_path)


def main():
    os.makedirs(FACE_DIR, exist_ok=True)

    detection_files = sorted(os.listdir(DETECTION_DIR))
    print(f"共 {len(detection_files)} 个检测结果，开始裁剪人脸…")

    for det_file in tqdm(detection_files):
        frame_name = det_file.replace(".json", ".jpg")

        frame_path = os.path.join(FRAME_DIR, frame_name)
        det_path = os.path.join(DETECTION_DIR, det_file)

        # 加载检测结果
        with open(det_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        faces = data.get("faces", [])

        # 裁剪每张人脸
        for idx, face in enumerate(faces):
            box = face["box"]
            save_name = f"{frame_name.replace('.jpg', '')}_face{idx}.jpg"
            save_path = os.path.join(FACE_DIR, save_name)

            crop_face(frame_path, box, save_path)

    print("➡️ 人脸裁剪完成！裁剪结果已输出到 faces/")


if __name__ == "__main__":
    main()
