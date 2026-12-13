from ultralytics import YOLO


model = YOLO("yolo11n.pt")

# Training configuration used in the master's thesis
model.train(
    data="/content/dataset/data.yaml",
    epochs=130,
    patience=40,
    batch=32,
    imgsz=640,
    device=0,
    optimizer="auto",


    close_mosaic=10,
    hsv_h=0.015,
    hsv_s=0.7,
    hsv_v=0.4,
    translate=0.1,
    scale=0.5,
    fliplr=0.0,
    mosaic=0.2,
    mixup=0.0,
    cutmix=0.0,
    copy_paste=0.0,
)
