# Orange Mug — 3D Keypoint Model

Height: 102 mm
Rim diameter: 88 mm
Total width including handle: 125 mm

Class name: mug
TF frame: mug

Origin: bottom-left corner of the bounding rectangle
at table level.

X: Towards the handle.
Y: From the nearest rim edge towards the opposite edge.
Z: Vertically upwards.

| Keypoint | Description | X (m) | Y (m) | Z (m) |
|---|---|---|---|---|
| k0 | Rim opposite handle | 0.000 | 0.044 | 0.102 |
| k1 | Rim above handle | 0.088 | 0.044 | 0.102 |
| k2 | Nearest rim point in reference orientation | 0.044 | 0.000 | 0.102 |
| k3 | Highest point inside handle opening | 0.103 | 0.044 | 0.082 |
| k4 | Lowest point inside handle opening | 0.090 | 0.044 | 0.045 |
| k5 | Outermost handle point | 0.125 | 0.044 | 0.070 |

Limitations:
The curved and glossy surface may cause reflections.
The handle defines the object's orientation.
Rim keypoints must remain fixed relative to the handle.
Demonstration views should keep at least four keypoints visible.
