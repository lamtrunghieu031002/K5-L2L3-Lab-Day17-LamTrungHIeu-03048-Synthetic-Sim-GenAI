"""Gán box sơ bộ cho ảnh trong ai_images/ bằng YOLO, ghi ra XML để mở lại với label_ai.py --resume.

    python scripts/prelabel_ai.py [--model yolo11x.pt] [--conf 0.35] [--out ai_images/boxes_auto.xml]

Box tự động chỉ là điểm bắt đầu: phải mở editor rà lại từng ảnh rồi mới tải boxes.xml.
"""
import argparse
from pathlib import Path
import sys

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simkit.cvat import write_xml  # noqa: E402

COCO_TO_ROAD = {0: "person", 2: "car", 7: "car", 5: "bus"}  # truck → car theo GUIDE
MIN_SIDE = 20

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--model", default=str(Path.home() / ".cache/sdgen/yolo11x.pt"))
parser.add_argument("--conf", type=float, default=0.35)
parser.add_argument("--out", type=Path, default=ROOT / "ai_images/boxes_auto.xml")
args = parser.parse_args()

from ultralytics import YOLO  # noqa: E402

paths = sorted(p for p in (ROOT / "ai_images").iterdir() if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"))
if not paths:
    sys.exit("Chưa có ảnh nào trong ai_images/")

model = YOLO(args.model)
images, found = {}, {}
for path in paths:
    with Image.open(path) as image:
        w, h = image.size
    images[path.name] = (w, h)
    result = model.predict(str(path), conf=args.conf, classes=list(COCO_TO_ROAD), verbose=False)[0]
    boxes = []
    for (x1, y1, x2, y2), cls in zip(result.boxes.xyxy.tolist(), result.boxes.cls.tolist()):
        x1, y1 = max(0.0, round(x1, 1)), max(0.0, round(y1, 1))
        x2, y2 = min(float(w), round(x2, 1)), min(float(h), round(y2, 1))
        if x2 - x1 < MIN_SIDE or y2 - y1 < MIN_SIDE:
            continue
        truncated = x1 <= 1 or y1 <= 1 or x2 >= w - 1 or y2 >= h - 1
        boxes.append({"label": COCO_TO_ROAD[int(cls)], "bounds": [x1, y1, x2, y2], "occluded": "0",
                      "attributes": {"truncated": "true" if truncated else "false", "source": "auto"}})
    found[path.name] = boxes
    counts = {c: sum(b["label"] == c for b in boxes) for c in ("person", "car", "bus")}
    print(path.name, counts)

write_xml(args.out, "Day17-ai-images", images, found)
print(f"{len(images)} ảnh → {args.out}. Mở: python scripts/label_ai.py --resume {args.out.relative_to(ROOT)}")
