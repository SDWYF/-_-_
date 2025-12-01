import os
import shutil
import subprocess
import sys
from config import VIDEO_PATH, FRAME_DIR, FPS


def has_ffmpeg() -> bool:
    """检查本地是否已有 FFmpeg。"""
    try:
        subprocess.run(
            ["ffmpeg", "-version"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=True,
            text=True,
        )
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def install_ffmpeg() -> bool:
    """尝试自动安装 FFmpeg（优先 Windows: winget/choco）。"""
    installers = []

    if os.name == "nt":
        if shutil.which("winget"):
            installers.append(["winget", "install", "-e", "--id", "Gyan.FFmpeg", "-h"])
        if shutil.which("choco"):
            installers.append(["choco", "install", "-y", "ffmpeg"])
    elif sys.platform == "darwin" and shutil.which("brew"):
        installers.append(["brew", "install", "ffmpeg"])

    for cmd in installers:
        print("尝试自动安装 FFmpeg:", " ".join(cmd))
        result = subprocess.run(
            cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
        )
        if result.returncode == 0 and has_ffmpeg():
            print("FFmpeg 安装成功。")
            return True
        print("安装命令失败，输出：", (result.stderr or result.stdout).strip())

    if not installers:
        print("未找到可用的自动安装方式，请手动安装 FFmpeg。")
    return False


def ensure_ffmpeg() -> bool:
    """确保 FFmpeg 可用，缺失时尝试自动安装。"""
    if has_ffmpeg():
        return True

    print("未检测到 FFmpeg，开始尝试自动安装…")
    if install_ffmpeg():
        return True

    print("自动安装失败，请手动安装 FFmpeg 后重试。")
    return False


def extract_frames_ffmpeg():
    if not ensure_ffmpeg():
        return

    # 创建 frames 文件夹
    os.makedirs(FRAME_DIR, exist_ok=True)

    # FFmpeg 抽帧命令
    cmd = [
        "ffmpeg",
        "-i",
        VIDEO_PATH,
        "-vf",
        f"fps={FPS}",
        f"{FRAME_DIR}/frame_%06d.jpg",
    ]

    print("开始抽帧…")
    process = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

    if process.returncode == 0:
        print("抽帧完成！所有图片已保存到:", FRAME_DIR)
    else:
        print("抽帧失败，请检查 FFmpeg 安装或输入路径。")
        if process.stderr:
            print(process.stderr.strip())


if __name__ == "__main__":
    extract_frames_ffmpeg()
