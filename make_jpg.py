from PIL import Image
import os
src = r"D:\WorkBuddy\005-自媒体运营达人分身\04-生产\普贤菩萨立体3D动画-团队\00-源\首帧-普贤菩萨-9x16.png"
dst = r"D:\DeepSeek Harness\_tmp_media_refs\puxian-first-frame-9x16.jpg"
im = Image.open(src).convert("RGB")
im.save(dst, "JPEG", quality=88, optimize=True)
print(im.size, os.path.getsize(dst))
