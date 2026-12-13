from ultralytics import YOLO

model = YOLO("best.pt")

metrics = model.val(
    data="data.yaml",
    split="test",
    imgsz=640,
    batch=32,
    device=0,
    augment=False,
    plots=True,
    save_json=True,
)

print(metrics.results_dict)
