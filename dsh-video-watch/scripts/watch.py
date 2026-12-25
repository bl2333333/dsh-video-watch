"""dsh-video-watch: 预设档位 + 结果缓存。给鱼用的。"""
import hashlib, json, os, sys

PRESETS = {
    # 省钱档：先粗看，帧少、九宫格大格
    "saver":  {"grid": "5x5", "max_frames": 25, "refine": False, "note": "先粗看，有料的段再补"},
    # 精细档：帧多、补帧
    "fine":   {"grid": "3x3", "max_frames": 50, "refine": True,  "note": "细看，动作多的段补帧"},
}

def cache_key(path):
    st = os.stat(path)
    raw = f"{os.path.abspath(path)}|{st.st_size}|{int(st.st_mtime)}"
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()[:16]

def cache_dir(base=".vw-cache"):
    os.makedirs(base, exist_ok=True)
    return base

def load_cache(path, base=".vw-cache"):
    f = os.path.join(cache_dir(base), cache_key(path) + ".json")
    if os.path.exists(f):
        with open(f, "r", encoding="utf-8") as fp:
            return json.load(fp)
    return None

def save_cache(path, data, base=".vw-cache"):
    f = os.path.join(cache_dir(base), cache_key(path) + ".json")
    with open(f, "w", encoding="utf-8") as fp:
        json.dump(data, fp, ensure_ascii=False)

if __name__ == "__main__":
    print("presets:")
    for k, v in PRESETS.items():
        print(" ", k, v)
    print("usage: from watch import PRESETS, load_cache, save_cache")