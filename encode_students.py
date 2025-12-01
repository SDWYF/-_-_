import os
import pickle
from insightface.app import FaceAnalysis
from insightface.utils import face_align
import cv2

# 学生照片目录
STUDENT_DIR = "student_faces"

# 输出的 embedding 库
OUTPUT_PKL = "students_embeddings.pkl"

def extract_name(filename):
    """
    从 '张三_1.jpg' 解析出姓名 '张三'
    """
    base = os.path.splitext(filename)[0]
    name = base.split("_")[0]
    return name

def main():
    # 初始化 InsightFace
    print("正在加载 InsightFace 模型…")
    app = FaceAnalysis(name='buffalo_l')
    app.prepare(ctx_id=0)  # CPU: 0、GPU: 0 或 -1

    embeddings = {}  # {姓名: [emb1, emb2, ...]}

    for file in os.listdir(STUDENT_DIR):
        path = os.path.join(STUDENT_DIR, file)
        if not os.path.isfile(path):
            continue

        name = extract_name(file)

        img = cv2.imread(path)
        if img is None:
            print(f"无法读取图像：{path}")
            continue

        faces = app.get(img)
        if len(faces) == 0:
            print(f"❌ 未检测到人脸：{path}")
            continue

        # 取置信度最高的人脸
        face = faces[0]

        # InsightFace 默认已经对齐并提供 embedding
        emb = face['embedding']

        if name not in embeddings:
            embeddings[name] = []
        embeddings[name].append(emb)

        print(f"✔ {file} 编码完成 -> {name}")

    # 保存 embedding 库
    with open(OUTPUT_PKL, "wb") as f:
        pickle.dump(embeddings, f)

    print("\n🎉 学生 embedding 库已生成！")
    print(f"保存到: {OUTPUT_PKL}")
    print("共编码学生数量：", len(embeddings))


if __name__ == "__main__":
    main()
