# match_faces.py
import os
import cv2
import numpy as np
import pickle
from tqdm import tqdm
from insightface.app import FaceAnalysis
from config import FACES_DIR, STUDENT_FACE_DIR

# 加载学生 embeddings
with open("students_embeddings.pkl", "rb") as f:
    student_db = pickle.load(f)

# InsightFace 模型初始化
app = FaceAnalysis(name="buffalo_l", providers=['CPUExecutionProvider'])
app.prepare(ctx_id=0, det_size=(640, 640))

output_file = "attendance_result.csv"
faces_list = sorted(os.listdir(FACES_DIR))

if len(faces_list) == 0:
    print("❌ 没有找到人脸裁剪图片，请检查 faces/ 目录路径！")
    exit()

results = []

for face_img in tqdm(faces_list, desc="匹配中"):
    img_path = os.path.join(FACES_DIR, face_img)

    img = cv2.imread(img_path)
    if img is None or img.size == 0:
        continue

    faces = app.get(img)

    if len(faces) == 0:
        continue

    # 取第一张人脸
    emb = faces[0].normed_embedding

    # 匹配学生库
    best_name = "Unknown"
    best_score = 0

    for stu_name, stu_embs in student_db.items():
        for ref_emb in stu_embs:
            score = np.dot(emb, ref_emb)
            if score > best_score:
                best_score = score
                best_name = stu_name

    if best_score >= 0.35:   # 阈值可调
        results.append([face_img, best_name, best_score])
    else:
        results.append([face_img, "Unknown", best_score])

# 写入CSV
with open(output_file, "w", encoding="utf-8") as f:
    f.write("file,student,score\n")
    for r in results:
        f.write(f"{r[0]},{r[1]},{r[2]:.4f}\n")

print(f"🎉 匹配完成，结果已输出： {output_file}")
