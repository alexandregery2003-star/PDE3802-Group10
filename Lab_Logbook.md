# PDE3802 — AI in Robotics
## Week 11 — From Keypoints to 3D Pose

**Group:** 10  
**Date:** 3 December 2026

## Part 0 — Docker Environment

- ROS 2 Jazzy
- OpenCV 4.11.0
- NumPy 1.26.4
- PyTorch 2.15.0+cpu
- Ultralytics 8.4.225
- Both ROS packages successfully built and verified.

## Part A — Object Selection


Five physical objects were selected for 3D pose estimation using ArUco markers and YOLO keypoint detection.

| Object | Method | Size (cm) | TF frame name | Reason for selection |
|---|---|---|---|---|
| White cardboard box | ArUco ID 0 | 8.5 × 7.5 × 5.0 | tagged_box | Rigid structure and flat surface for marker attachment. |
| Sagrada Família book | ArUco ID 1 | 16.0 × 15.5 × 1.6 | tagged_book | Large, flat surface suitable for marker detection. |
| LG TV remote | Keypoints | 15.2 × 4.6 × 3.5 | remote | Distinctive coloured buttons and identifiable visual features. |
| Blue and black stapler | Keypoints | 17.5 × 2.6 × 7.5 | stapler | Distinctive shape, handles and mechanical features. |
| Orange mug | Keypoints | 10.2 height × 8.8 diameter × 12.5 overall width | mug | Distinctive handle and identifiable geometric features. |

### A1 — ArUco Marker Preparation

- Dictionary: DICT_5X5_100
- Cardboard box marker: ID 0
- Book marker: ID 1
- Measured black square width (ID 0): 50 mm
- Measured black square width (ID 1): 50 mm
- marker_length_m: 0.050
- Both markers were printed and attached to flat surfaces with their white margins preserved.

Reference photographs were taken using an iPhone and transferred to the MacBook using AirDrop. The training dataset will be captured separately using the calibrated Raspberry Pi USB camera at 640 × 480 pixels.

The stapler will remain in the same resting position throughout dataset collection to maintain consistent geometry.

## Part B — Camera Calibration

### Experimental results

| Parameter | Result |
|---|---:|
| Camera | Microdia USB Camera |
| Resolution | 640 × 480 |
| Chessboard inner corners | 9 × 6 |
| Square size | 25 mm |
| Images captured | 80 |
| Valid images | 20 |
| Initial RMS error | 0.339 px |
| Final RMS error | 0.289 px |
| fx | 964.685 |
| fy | 967.896 |
| cx | 267.743 |
| cy | 160.723 |

### Q1 — What RMS reprojection error did you get, and what are fx, fy, cx, cy? Why must the calibration resolution match the resolution used at runtime?

The final camera calibration achieved an RMS reprojection error of 0.289 pixels using 20 valid chessboard images. The intrinsic parameters were fx = 964.685, fy = 967.896, cx = 267.743 and cy = 160.723 pixels.

The calibration resolution must match the runtime resolution because the intrinsic parameters are expressed in pixel coordinates. A resolution mismatch without adjusting these parameters could result in inaccurate 3D pose estimation.

## Part C — Design Keypoints and 3D Models

All three keypoint objects have been measured using
a ruler and a consistent right-handed coordinate system.

Six keypoints are defined for each object, giving
18 keypoints in total. All coordinates are in metres.

### Object Dimensions

| Object | Dimensions |
|---|---|
| LG remote | 152 x 46 x 35 mm |
| Stapler | 175 x 30 x 80 mm |
| Orange mug | 102 mm height, 88 mm rim diameter, 125 mm total width |

### 3D Model Documentation

- docs/keypoints_remote.md
- docs/keypoints_stapler.md
- docs/keypoints_mug.md

Each file contains the object coordinate system,
keypoint descriptions and 3D coordinates.

### Q2 — Which object is the hardest for keypoint pose, and why?

The orange mug is expected to be the most challenging
object for keypoint pose estimation because its body
is almost rotationally symmetric and has few
distinctive features.

Its curved and glossy surface can cause reflections.
The handle provides an orientation reference, but
some keypoints may become hidden when the mug rotates.

The remote has distinctive coloured buttons, while
the stapler has identifiable rivets, joints and a
yellow slider.

The mug will require carefully selected viewpoints
to ensure at least four keypoints remain visible.

Status: Keypoint design and measurements completed.
Pose accuracy was subsequently evaluated in Part G.

## Part D — Dataset Collection

The dataset was captured using the Raspberry Pi
and Microdia USB camera at 640 x 480 resolution.

### Original Dataset

| Category | Images |
|---|---:|
| Remote | 120 |
| Stapler | 100 |
| Mug | 130 |
| Mixed objects | 80 |
| Background | 20 |
| Total | 450 |

Different object orientations, positions, distances,
lighting conditions and backgrounds were included.

The images were transferred to the MacBook and
uploaded to Roboflow for keypoint annotation.

Status: Completed.

## Part E — Roboflow Annotation

Project: pde3802-group10
Workspace: pde3802pi10
Project type: Keypoint Detection
Dataset version: 2

Three object classes were defined:
- mug
- remote
- stapler

Each class contains six ordered keypoints.

AI-assisted annotation was used, followed by
manual review and correction of identified errors.

### Dataset Distribution

| Split | Images |
|---|---:|
| Training | 945 |
| Validation | 90 |
| Testing | 45 |
| Total | 1080 |

Training augmentation included brightness,
exposure and blur adjustments.

Horizontal and vertical flipping were avoided
to preserve physical keypoint correspondence.

The dataset was exported in YOLOv8 pose format.

Subsequent testing identified remaining annotation
inconsistencies, particularly for the mug and stapler.

Status: Dataset generated and exported.
Annotation quality requires further improvement.

## Part F — Model Training

The YOLO11n-pose model was trained in Google Colab
using a Tesla T4 GPU.

### Training Configuration

| Parameter | Value |
|---|---|
| Model | YOLO11n-pose |
| Epochs | 150 |
| Image size | 416 x 416 |
| Batch size | 16 |
| Patience | 30 |
| Rotation augmentation | 10 degrees |
| Horizontal flip | Disabled |
| Vertical flip | Disabled |
| Training duration | Approximately 29 minutes |
| Classes | 3 |
| Keypoints per class | 6 |

### Q3 — Final Validation Results

| Metric | Bounding Box | Pose |
|---|---:|---:|
| Precision | 97.0% | 85.6% |
| Recall | 93.7% | 81.9% |
| mAP50 | 96.1% | 78.8% |
| mAP50-95 | 89.6% | 64.4% |

### Performance by Class

| Object | Box mAP50 | Pose mAP50 |
|---|---:|---:|
| Remote | 97.0% | 96.9% |
| Mug | 96.2% | 72.1% |
| Stapler | 95.1% | 67.2% |

Training and validation losses decreased during
training, with no obvious signs of overfitting
in the learning curves.

Visual inspection showed successful object detection.
The remote achieved the strongest validation
keypoint performance.

However, validation performance alone does not
guarantee accurate real-world 3D pose estimation.

### Model Export

The best PyTorch model was exported successfully
to NCNN format for Raspberry Pi deployment.

Files:
- best.pt
- best_ncnn_model/
- model.zip

Training graphs, validation predictions and model
files were downloaded and backed up on the MacBook.

Status: Training, evaluation and export completed.

## Part G — Offline Pose Estimation

The objects.yaml configuration was updated with
all 18 measured 3D keypoints in metres.

The configuration was checked against the original
physical measurement documents.

The lecturer's kp_pnp_check.py script was used
with the trained model, camera calibration and
five fresh test images.

Initial photographs were improved using a custom
live camera interface running on the Raspberry Pi
and accessed through VS Code port forwarding.

The improved photographs were evaluated using
OpenCV solvePnP in Google Colab.

### Automatic Pose Estimation Results

| Test | Object | Z (m) | Reprojection (px) |
|---|---|---:|---:|
| Individual | Remote | 0.398 | 7.6 |
| Individual | Mug | 0.493 | 18.5 |
| Individual | Stapler | 0.531 | 43.0 |
| Mixed 1 | Remote | 0.410 | 4.2 |
| Mixed 1 | Mug | 0.536 | 19.1 |
| Mixed 1 | Stapler | N/A | N/A |
| Mixed 2 | Remote | 0.345 | 7.4 |
| Mixed 2 | Mug | 0.546 | 15.4 |
| Mixed 2 | Stapler | N/A | N/A |

The stapler had insufficient confident keypoints
in both mixed scenes.

The configured maximum reprojection error is
8 pixels. Only the three remote estimates were
within this threshold.

Low reprojection error alone does not guarantee
a physically correct pose.

### Q4 — Distance Accuracy

The remote was positioned approximately 0.50 m
in front of the calibrated camera.

Automatic YOLO keypoint estimation:

- Reference depth: 0.500 m
- Estimated Z: 0.398 m
- Depth difference: 10.2 cm
- Relative depth error: 20.4%
- Reprojection error: 7.6 pixels
- Keypoints used: 6

### Additional Manual Keypoint Experiment

Six 2D keypoints were manually selected from the
remote test photograph using a pixel coordinate grid.

The same camera calibration, 3D object coordinates
and pose estimation function were retained.

Results:

- Estimated Z: 0.485 m
- Depth difference: 1.49 cm
- Relative depth error: approximately 2.98%
- Reprojection error: 1.27 pixels
- Keypoints used: 6

The reprojection error decreased by approximately
83.3% compared with automatic keypoint estimation.

This provides evidence that inaccurate automatic
keypoint localisation is a major contributor to
the remote's pose estimation error.

The reference distance was approximate, and the
comparison assumes it corresponds to the object
origin along the camera optical axis.

The manual experiment does not replace automatic
model evaluation.

### Limitations and Proposed Improvements

- Correct inconsistent Roboflow keypoint annotations.
- Improve visibility and occlusion labelling.
- Increase diversity of backgrounds and orientations.
- Verify mug and stapler 3D measurements independently.
- Retrain after improving annotation quality.
- Evaluate using independent, previously unseen images.
- Retain the 8-pixel reprojection rejection threshold.

### Evidence and Backup

- Google Colab notebook
- model.zip
- pnp_test.zip
- pnp_retake.zip
- Group10_Pose_Evidence.zip
- Camera calibration file
- Three measured 3D keypoint documents
- Original and improved pose estimation images

## Lab 1 Final Status

Object preparation: Completed.
Camera calibration: Completed.
3D keypoint measurements: Completed.
Dataset collection: Completed.
Roboflow annotation: Completed with limitations.
Model training: Completed.
NCNN export: Completed.
Offline pose estimation: Tested.
Questions 1-4: Documented.

Automatic pose reliability: Requires improvement.
Group repository synchronisation: To be verified.
Final lecturer sign-off: Pending.
