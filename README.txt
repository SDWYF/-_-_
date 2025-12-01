# 📘 课堂人脸考勤系统 – 项目完整启动说明文档

本项目可将一段课堂视频自动转换为：

- 抽帧 → 检测人脸 → 裁剪人脸  
- 两种方式识别学生（CompreFace / 本地比对）  
- 最终生成出勤 Excel  

内容完全自动化、模块化、可复现。

---

# 🧭 一、运行前环境准备

## 1. 安装 Anaconda（必需）
下载：https://www.anaconda.com/download

创建虚拟环境：

```bash
conda create -n class_attendance python=3.9
conda activate class_attendance
安装必要依赖：

bash
复制代码
pip install pandas requests opencv-python numpy
（没有深度学习依赖，任何电脑能运行）

2. 安装 FFmpeg（用于视频抽帧）
下载：https://ffmpeg.org/download.html

验证：

bash
复制代码
ffmpeg -version
3. 启动 CompreFace（如使用在线识别方式）
需要 Docker Desktop
https://www.docker.com/products/docker-desktop/

进入 CompreFace 文件夹执行：

bash
复制代码
docker compose up -d
访问：

arduino
复制代码
http://localhost:8000
创建 Face Recognition 应用
获得 API KEY（用于识别）。

🧭 二、项目目录结构（给别人看的）
graphql
复制代码
project/
│
├── input/                # 原始课堂视频（你放在这）
├── frames/               # 视频抽出的逐帧图片（自动生成）
├── detections/           # 每帧检测的人脸 JSON 结果
├── faces/                # 裁剪的人脸图片（识别用）
│
├── student_faces/        # 每个学生的注册照片（1 张也可以）
│
├── attendance_result.csv # 出勤统计结果（最终生成）
│
├── extract_frames.py           # 抽帧脚本
├── retina_detect_faces.py      # 检测人脸脚本（RetinaFace）
├── crop_faces.py               # 裁剪人脸脚本
│
├── encode_students.py          # 本地识别：提取学生向量
├── match_faces.py              # 本地识别：匹配人脸向量
│
├── upload_students.py          # 在线识别：上传学生库到 CompreFace
├── recognize_faces.py          # 在线识别：识别裁剪人脸
│
└── attendance_report.py        # 根据识别结果统计出勤
🧭 三、全流程如何启动（一步步让别人能跑通）
下面是别人收到你的项目后必须执行的标准流程。

⭐ 第 1 步：准备课堂视频
把课堂视频放到：

bash
复制代码
project/input/
例如：

bash
复制代码
project/input/class1.mp4
⭐ 第 2 步：视频抽帧
进入 project 目录：

bash
复制代码
cd project
python extract_frames.py
效果：

1 秒抽 1 帧

输出到 frames/

⭐ 第 3 步：人脸检测（使用 RetinaFace）
bash
复制代码
python retina_detect_faces.py
效果：

检测每帧中的所有人脸

JSON 输出存入 detections/

⭐ 第 4 步：裁剪每一张人脸
bash
复制代码
python crop_faces.py
效果：

所有人脸均被裁剪

存入 faces/

到此，“识别前的数据准备已经完成”。

⭐ 第 5 步：识别学生（两种方式任选一种）
📌 方式 1：在线识别模式（推荐，使用 CompreFace）
（1）确保 CompreFace 在运行
bash
复制代码
docker compose up -d
（2）上传学生注册照片
学生照片放在：

bash
复制代码
project/student_faces/
文件名 = 学生名，例如：

复制代码
张三.jpg
李四.jpg
执行：

bash
复制代码
python upload_students.py
效果：

自动将所有学生注册入 CompreFace

不需手动点击页面

（3）识别裁剪人脸
bash
复制代码
python recognize_faces.py
效果：

自动识别 faces/ 中所有裁剪人脸

判断逻辑包含：

similarity 阈值

第一名 vs 第二名差值比较

排除模糊识别

输出到 recognized_log.csv

📌 方式 2：本地识别模式（离线，无需 CompreFace）
（1）提取学生向量
bash
复制代码
python encode_students.py
输出：

复制代码
students_embeddings.pkl
（2）匹配所有裁剪人脸
bash
复制代码
python match_faces.py
输出：

复制代码
match_result.csv
⭐ 第 6 步：最终出勤统计（两种识别方式都需要）
使用 CSV 结果生成出勤 Excel：

bash
复制代码
python attendance_report.py
输出：

复制代码
attendance.xlsx
包含：

| 学生 | 出现次数 | 出勤率 |

🧭 四、各文件作用说明（别人最需要看的部分）
下面是你项目中所有文件的含义解释，让别人一眼能理解整个系统：

📂 核心文件说明
extract_frames.py
使用 FFmpeg 将视频抽成 1 秒 1 帧

输出到 frames/

retina_detect_faces.py
使用 RetinaFace 检测每张帧中的人脸

结果保存为 JSON（detections/）

crop_faces.py
根据检测坐标裁剪人脸

输出到 faces/

📂 在线识别（CompreFace）相关
upload_students.py
自动将 student_faces/ 下的照片上传到 CompreFace

每张注册照片生成一个 “subject”（学生）

recognize_faces.py
调用 CompreFace API 识别 faces/ 下的人脸

包含高级可靠性判断：

similarity 最低阈值

第一与第二名差值

模糊识别排除

输出 recognized_log.csv

📂 本地识别模式
encode_students.py
计算学生照片 embedding

保存 students_embeddings.pkl

match_faces.py
为裁剪人脸计算 embedding

与每个学生比较

输出 match_result.csv

📂 后处理
attendance_report.py
统计 CSV（识别结果）

计算学生出现次数和出勤率

输出 attendance.xlsx

🧭 五、最终给别人执行的完整命令流程（复制即用）
无论谁拿到项目，按以下顺序执行即可跑通：

bash
复制代码
conda activate class_attendance

python extract_frames.py
python retina_detect_faces.py
python crop_faces.py

# --- 任选其一 ---
# 在线识别（推荐）
python upload_students.py
python recognize_faces.py

# 本地识别
python encode_students.py
python match_faces.py

# 最终生成出勤表
python attendance_report.py