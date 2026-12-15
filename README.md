# PDE3802 - AI in Robotics
## Assessment 2 - Group 10

### Project Overview

This project implements a hybrid real-time object detection
and 3D pose estimation system on a Raspberry Pi using ROS 2
Jazzy, OpenCV, ArUco markers and YOLO11 Pose.

The system estimates object position and orientation and
publishes individual TF frames for visualisation in RViz2.

### Group Members

- Alexandre Gery
- Aba Nuni SSenyange

### Final Objects

| Object | Detection Method | TF Frame |
|---|---|---|
| White box | ArUco ID 0 | tagged_box |
| Book | ArUco ID 1 | tagged_book |
| Casio calculator | YOLO11 Pose | calculator |
| HUGO box | YOLO11 Pose | hugo_box |
| LG remote | YOLO11 Pose | remote |

### System Architecture

Camera -> OpenCV image acquisition

ArUco detection / YOLO11 keypoint detection

2D-to-3D keypoint correspondence -> SolvePnP

Reprojection error validation -> Pose smoothing

ROS 2 TF broadcasting -> RViz2 visualisation

### Hardware and Software

- Raspberry Pi
- USB camera, 640 x 480 resolution
- ROS 2 Jazzy
- Docker
- OpenCV
- Ultralytics YOLO11n-pose
- NCNN inference backend
- RViz2
- Roboflow
- Google Colab with NVIDIA Tesla T4 GPU

### Dataset and Model Training

The final Version 3 dataset contains 440 original images
and 1058 images after training augmentation.

| Dataset Split | Images |
|---|---:|
| Training | 927 |
| Validation | 86 |
| Testing | 45 |
| Total | 1058 |

Training configuration:

- Model: YOLO11n-pose
- Epochs: 150
- Input resolution: 416 x 416
- Batch size: 16
- Classes: 3
- Keypoints per object: 6
- Random seed: 42
- Horizontal and vertical flipping disabled

The calculator and HUGO box replaced the mug and stapler
after earlier experiments revealed inconsistent geometric
pose estimation.

The trained model was exported to NCNN for deployment
on the Raspberry Pi.

### Test Dataset Evaluation

| Metric | Object Detection | Keypoint Detection |
|---|---:|---:|
| Precision | 99.86% | 99.86% |
| Recall | 100% | 100% |
| mAP50 | 100% | 100% |
| mAP50-95 | 98.89% | 99.20% |

These results describe performance on the collected test
dataset and do not guarantee equivalent performance in
unseen environments.

### Offline 3D Pose Validation

| Object | Accepted Poses | Mean Reprojection Error |
|---|---:|---:|
| Calculator | 13/13 | 2.46 px |
| HUGO box | 19/19 | 2.82 px |
| Remote | 16/17 | 1.94 px |

Overall acceptance rate: 48/49 (97.96%).

### Pose Estimation Configuration

- Camera resolution: 640 x 480
- ArUco dictionary: DICT_5X5_100
- Marker size: 50 mm
- Object confidence threshold: 0.5
- Keypoint confidence threshold: 0.5
- Minimum valid keypoints: 4
- Maximum YOLO reprojection error: 8 pixels
- Pose smoothing alpha: 0.6

All physical keypoint coordinates are expressed in metres.

### Installation

The system was developed using the PDE3802 ROS 2 Jazzy
Docker laboratory environment.

Clone the repository on the Raspberry Pi:

    git clone https://github.com/alexandregery2003-star/PDE3802-Group10.git

    cd PDE3802-Group10

    mkdir -p ~/ros2_ws/src/pde3802_pose

    cp -a pde3802_pose/. ~/ros2_ws/src/pde3802_pose/

The final model archive is named:

    Group10_Final_Model_V3.zip

The exported NCNN model must be placed at:

    ~/ros2_ws/src/pde3802_pose/models/v3/best_ncnn_model/

Required model files:

- model.ncnn.bin
- model.ncnn.param
- metadata.yaml
- model_ncnn.py

The model archive is maintained separately from Git.
Access must be provided to authorised assessors.

Enter the ROS 2 Docker environment:

    cd ~/pde3802_docker
    docker compose exec ros bash

Build the ROS 2 package:

    cd /root/ros2_ws
    source /opt/ros/jazzy/setup.bash
    colcon build --symlink-install --packages-select pde3802_pose
    source install/setup.bash

### Running the System

Inside the ROS 2 container:

    export ROS_DOMAIN_ID=10
    export DISPLAY=:0
    export XAUTHORITY=/tmp/rviz.Xauthority
    ros2 launch pde3802_pose pose_demo.launch.py

The launch file starts the static camera transformation,
object pose estimation node and RViz2.

### Expected Output

The system publishes dynamic TF transformations containing:

- Object frame identifier
- Parent camera frame
- Timestamp
- Translation in metres
- Quaternion orientation

The TF hierarchy consists of:

    camera_link
      camera_optical_frame
        tagged_box
        tagged_book
        calculator
        hugo_box
        remote

The optical coordinate system uses X right, Y down and
Z forward.

To inspect the published transformations:

    ros2 topic echo /tf

To inspect an individual object:

    ros2 run tf2_ros tf2_echo camera_optical_frame calculator

### Live System Validation

All five objects produced accepted live pose estimates.

Simultaneous tracking of all five objects was demonstrated
in a single TF message with a shared timestamp.

Invalid PnP solutions and excessive reprojection errors
are rejected. Exception handling was added following an
OpenCV numerical failure, and subsequent live testing
confirmed continued operation after rejected poses.

### Limitations

- Occlusion may reduce the number of valid keypoints.
- Lighting and viewing angle affect pose estimation.
- Tracking can be intermittent.
- Pose depth estimates may differ from physical distances.
- Low reprojection error does not guarantee accurate depth.
- Similar images across dataset splits may inflate metrics.
- The final deployment uses a USB camera.
- Camera calibration and device settings are hardware-specific.

### Troubleshooting

If the camera fails to open, check the device on the Pi:

    v4l2-ctl --list-devices

Update the camera device in config/objects.yaml if required.

If RViz cannot open, refresh graphical authentication on
the Raspberry Pi host:

    docker cp ~/.Xauthority ros_dev:/tmp/rviz.Xauthority

    docker compose exec ros chmod 600 /tmp/rviz.Xauthority

If the model fails to load, verify the NCNN model path
and confirm that all required model files are present.

### Evidence and Documentation

- Lab_Logbook.md: dataset, calibration and model development.
- Lab2_Logbook.md: ROS 2 integration and validation.
- evidence/lab1/v3/: training and evaluation results.
- evidence/lab2/: TF recordings and depth validation.
- docs/: physical object keypoint documentation.

### Third-Party Licensing

The exported Ultralytics model identifies its licence as
AGPL-3.0. Original third-party licence notices must be
retained and applicable distribution requirements respected.

### Individual Group Responsibilities

#### Alexandre Gery

- Camera calibration and hardware configuration.
- Dataset collection, annotation and preparation.
- YOLO model training, evaluation and optimisation.
- Physical 3D keypoint modelling.
- NCNN model export and deployment.
- Raspberry Pi and ROS2 integration.
- TF broadcasting and RViz visualisation.
- System testing and troubleshooting.
- GitHub repository management and technical documentation.

#### Aba Nuni SSenyange

Assigned responsibilities for the final assessment:

- Presentation preparation.
- Review of project documentation.
- Presentation of project objectives and limitations.
- Assistance during the live demonstration.
- Preparation for the assessment Q&A.

## Video Demonstration

The final video demonstrates all five objects, 3D pose estimation,
object movement and TF visualisation in RViz.

[Download the video demonstration](https://github.com/alexandregery2003-star/PDE3802-Group10/releases/tag/v1.0)
