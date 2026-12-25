"""dsh-video-watch 启动自检：缺什么，直接告诉你装什么。"""
import shutil, sys, importlib.util

def has_mod(name):
    return importlib.util.find_spec(name) is not None

def main():
    ok = True
    for exe, hint in (("ffmpeg", "winget install Gyan.FFmpeg  (或用包管理器装 ffmpeg)"),
                      ("ffprobe", "装 ffmpeg 时自带 ffprobe")):
        found = shutil.which(exe)
        print(("[OK]   " if found else "[缺]   ") + exe + ("" if found else "  → " + hint))
        ok = ok and bool(found)
    for mod, hint in (("faster_whisper", "pip install faster-whisper  (语音转写，可选)"),
                      ("pytesseract", "pip install pytesseract  (OCR，可选)")):
        found = has_mod(mod)
        print(("[OK]   " if found else "[可选缺] ") + mod + ("" if found else "  → " + hint))
    print("\n核心依赖齐了，可以跑。" if ok else "\n核心依赖还缺，按上面的提示装。")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())