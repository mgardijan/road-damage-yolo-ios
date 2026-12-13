from ultralytics import YOLO

model = YOLO("best.pt")

model.export(
    format="coreml",
    imgsz=640,
    batch=1,
    quantize=16,
    nms=True,
)
