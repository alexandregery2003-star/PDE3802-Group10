# PDE3802 - Group 10
## Week 11 Lab 2 - ROS2, TF and RViz

### 14 December 2026

## Part A - Docker Environment
- ROS2 Jazzy Docker environment verified.
- ros_dev container running successfully.
- Existing coursework files preserved.

## Part B - RViz
- RViz launched successfully.
- Remote visualisation tested using Raspberry Pi Connect.

## Part C - ROS2 Refresher
- ROS2 nodes and topics inspected.
- Talker publishing frequency measured at 1.000 Hz.
- TransformStamped message structure inspected.

### Q1
Each object requires a unique child frame so that its
position and orientation can be tracked independently.

### Q2
TransformStamped contains a timestamp, parent frame ID,
child frame ID, XYZ translation and XYZW quaternion.
The parent is header.frame_id and the child is child_frame_id.

## Part D - Static TF

Parent frame: camera_optical_frame
Child frame: test_object

Translation (m): [0.100, 0.000, 0.500]
Quaternion: [0.000, 0.000, 0.382499, 0.923956]
Yaw: 0.785 radians (44.977 degrees)

### Q3
The measured quaternion agrees with the theoretical
quaternion for a rotation of 0.785 radians about Z.

### Q4
The camera optical frame uses:
- X: right
- Y: down
- Z: forward

Both frames were visualised successfully in RViz.
The invalid map fixed-frame test was performed and
the correct camera optical frame was restored.

## Evidence
- evidence/lab2/static_tf_tree.pdf
- evidence/lab2/static_tf_lab2.rviz

## Coursework Development
Parts A-D have been performed.
Dynamic TF, live ArUco tracking, YOLO integration
and final five-object validation remain outstanding.

The offline keypoint pose accuracy issues identified
in Lab 1 must be addressed before the final demonstration.

## Part E - Dynamic TF Broadcaster

- Python ROS2 broadcaster implemented successfully.
- Package built successfully in 6.17 seconds.
- Target publishing frequency: 20 Hz.
- Measured publishing frequency: 19.999 Hz.
- Standard deviation: 0.00018 seconds.
- Two uniquely named dynamic TF frames published.
- Both objects share the same camera parent frame.
- Both transformations published in a single message.
- Circular trajectory radius: 0.20 m.
- Centre depth: 0.50 m.
- Both dynamic frames visualised successfully in RViz.
- RViz Global Status and TF Status: OK.
- RViz display rate: 31 FPS.

### Q5
Both dynamic object frames disappeared after stopping
the broadcaster. The configured frame timeout is
2 seconds. This prevents stale object positions
from being displayed as current detections.

### Troubleshooting
Docker initially could not access the X11 display.
The issue was resolved by copying the host Xauthority
file into the container and setting XAUTHORITY.
Authentication credentials must not be committed.

Part E: completed successfully.

## Part F - Real ArUco Object Pose Estimation

- Correct Group 10 object configuration synchronised.
- Calibration files verified using SHA-256.
- USB camera successfully opened at 640x480.
- ArUco dictionary: DICT_5X5_100.
- Marker dimensions: 50 mm.
- Marker 0: tagged_box.
- Marker 1: tagged_book.
- Both objects detected and visualised in RViz.
- Simultaneous detection successfully observed.
- Live annotated camera feed displayed in RViz.
- Initial box reprojection error: 0.0 to 1.1 px.

### Depth Accuracy
- Nominal reference distance: 0.400 m.
- Final estimated depth: 0.399 m.
- Absolute difference from nominal distance: 0.001 m.
- Percentage difference: 0.25%.
- Final 12 distinct depth readings within the 2 cm tolerance.

### Q6 - Movement
- Horizontal X increased from -0.061 to +0.145 m.
- Downward movement increased Y from -0.005 to +0.133 m.
- Depth remained approximately 0.50 m.
- Directional tracking verified.
- Exact physical displacement not independently verified.

### Q7 - Occlusion
- Covering the marker caused its TF frame to disappear
  from RViz after the configured timeout.
- The last cached transform retained its timestamp.
- Uncovering the marker resumed pose estimation
  and restored the TF frame.

Part F: functional tests completed successfully.

## Part G - One-command Launch

- Saved custom RViz configuration as pose_demo.rviz.
- Package rebuilt successfully in 8.46 seconds.
- One-command ROS2 launch successfully tested.
- Static camera transformation published.
- Object pose estimation node started automatically.
- RViz started automatically with the live camera feed.
- Fixed frame: camera_link.
- Global Status: OK.
- Both ArUco objects detected simultaneously.
- RViz displayed approximately 20 FPS.
- X11 authentication configured successfully.

Part G: completed successfully.


## Part H - Final YOLO Pose Integration (Version 3)

### 15 December 2026

The final YOLO11n-pose NCNN model was deployed
successfully on the Raspberry Pi.

The final five objects are:

| Object | Method | TF Frame |
|---|---|---|
| White box | ArUco | tagged_box |
| Book | ArUco | tagged_book |
| Calculator | YOLO Pose | calculator |
| HUGO box | YOLO Pose | hugo_box |
| LG remote | YOLO Pose | remote |

### Pose Estimation Pipeline

- Camera acquisition at 640 x 480.
- ArUco marker detection.
- NCNN keypoint inference at 416 x 416.
- SQPNP pose estimation.
- Levenberg-Marquardt pose refinement.
- Minimum four valid keypoints.
- Reprojection error rejection above 8 pixels.
- Translation and quaternion smoothing.
- Dynamic TF publication.
- RViz2 visualisation.

### Numerical Robustness

An OpenCV SQPNP numerical assertion caused an
initial interruption during live testing.

Exception handling was added to reject invalid
PnP solutions without terminating the ROS2 node.

Non-finite rotation and translation vectors and
non-positive depth estimates are rejected.

Subsequent live testing demonstrated continued
operation with intermittent pose rejections.

### Simultaneous Multi-object Validation

- Parsed TF messages: 43.
- Messages containing all five objects: 26.
- Five-object message proportion: 60.47%.

| TF Frame | Message Appearances |
|---|---:|
| calculator | 42 |
| hugo_box | 42 |
| remote | 41 |
| tagged_book | 35 |
| tagged_box | 26 |


The recorded message proportion describes this
test sequence, not a general detection accuracy.

### Physical Depth Validation

The nominal target depth was 0.500 m.
Exact ground-truth depth was not independently
verified.

| Test | Samples | Mean Depth (cm) | Absolute Mean Bias (cm) |
|---|---:|---:|---:|
| Calculator initial | 13 | 56.06 | 6.06 |
| Calculator retest | 14 | 80.39 | 30.39 |
| Comparison: tagged_box | 8 | 55.65 | 5.65 |
| Comparison: calculator | 12 | 56.05 | 6.05 |
| Final test: tagged_box | 6 | 51.94 | 1.94 |
| Final test: hugo_box | 8 | 53.02 | 3.02 |
| Final test: remote | 8 | 48.54 | 1.46 |

Mean paired ArUco-calculator depth difference: 6.14 mm across 8 simultaneous samples.


### Interpretation

The calculator initially showed variable depth
estimation, particularly at less favourable
viewing angles.

The subsequent ArUco comparison demonstrated
closer agreement between the two methods.

Agreement between estimated depths does not
establish absolute physical accuracy.

The HUGO box and remote also produced live
depth estimates close to the nominal target.

### Evidence

- evidence/lab2/v3_multi_object_tf.txt
- evidence/lab2/calculator_50cm_test.txt
- evidence/lab2/calculator_50cm_retest.txt
- evidence/lab2/depth_comparison_test.txt
- evidence/lab2/v3_remaining_depth_test.txt

## Part I - Final Technical Status

- ROS2 Jazzy environment: Operational.
- Camera acquisition: Operational.
- Static TF transformation: Verified.
- Dynamic TF broadcasting: Verified.
- Multiple dynamic frames: Verified.
- ArUco pose estimation: Verified.
- YOLO keypoint pose estimation: Verified.
- NCNN model deployment: Verified.
- Simultaneous five-object tracking: Verified.
- One-command launch: Verified.
- RViz2 visualisation: Operational.
- Physical depth accuracy: Evaluated with limitations.
- Controlled movement validation for every final object:
  Additional evidence recommended.
- Final lecturer sign-off: Pending.

## Final Movement Validation - 15 December 2026

A 90-second TF recording was performed to evaluate
dynamic object pose updates.

| Object | Samples | X Range (cm) | Y Range (cm) | Z Range (cm) | Displacement (cm) |
|---|---:|---:|---:|---:|---:|
| White box | 25 | 7.86 | 6.37 | 7.16 | 7.27 |
| Book | 28 | 16.05 | 8.76 | 12.17 | 14.82 |
| Calculator | 37 | 17.19 | 9.79 | 13.47 | 18.76 |
| HUGO box | 34 | 12.88 | 6.71 | 15.59 | 6.52 |
| Remote | 35 | 20.20 | 13.17 | 27.68 | 10.60 |

Total unique object pose samples: 159.

All five object frames demonstrated changing
translation coordinates during the recording.

Displacement represents the Euclidean distance
between the first and last estimated positions.

Physical displacement was not independently measured.
Pose estimation noise may contribute to the changes.

### Final Visual Evidence

- evidence/lab2/v3_movement_test.txt
- evidence/lab2/v3_all_five_objects_rviz.png

Dynamic pose updates: Verified for all five objects.

Lecturer sign-off: Pending.
