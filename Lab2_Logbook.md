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
