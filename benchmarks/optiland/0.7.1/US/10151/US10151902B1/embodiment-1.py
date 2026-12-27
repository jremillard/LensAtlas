"""US10151902B1/embodiment-1: miniature camera lens, 7 elements, 3.967 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.967 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (4.017, 0.18, (1.7225, 29.23)),
    (2.647, 0.14, None),
    (2.926, 0.611, (1.5445, 55.99)),
    (-11.922, 0.03, None),  # 5
    (5.592, 0.304, (1.6713, 19.24)),
    (4.916, 0.459, None),
    (16.562, 0.415, (1.6713, 19.24)),
    (4.661, 0.351, None),
    (-9.57, 1.049, (1.729, 54.04)),  # 10
    (-1.136, 0.02, None),
    (7.736, 0.341, (1.5352, 56.12)),
    (4.516, 0.1, None),
    (5.353, 0.188, (1.5352, 56.12)),
    (1.031, 1.154, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.899, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0949, -2.7024e-02, 3.3835e-03, 7.3161e-03, 2.8871e-03, -4.4997e-03, 1.8512e-03, 0.0),
    3: (-3.5085, -2.112e-02, -4.7725e-03, 1.5907e-02, 7.5172e-03, -1.2417e-02, 2.7325e-03, 0.0),
    4: (-7.8049, -2.3861e-02, -3.4636e-02, -2.5885e-02, 4.7666e-04, 1.6407e-02, -2.0762e-02, 0.0),
    5: (86.804, -8.1343e-02, -2.0096e-02, -5.2434e-03, 5.1939e-03, 1.4415e-04, -7.4546e-03, 2.7402e-03),
    6: (0.0, -6.9427e-03, 8.2617e-03, 7.8462e-03, -4.4404e-03, -3.8996e-05, 2.4262e-04, -2.4668e-04),
    7: (0.0, 8.2947e-03, 8.4758e-03, 3.8224e-03, -5.456e-04, -2.4103e-03, 1.0838e-03, -7.9801e-04),
    8: (-37.539, -1.1473e-01, -9.3512e-03, -1.1877e-02, 8.8402e-03, 7.2908e-03, 1.2663e-03, -2.349e-03),
    9: (7.9838, -7.4131e-02, -4.9573e-03, -3.7286e-05, -9.7483e-04, 2.6807e-04, 0.0, 0.0),
    10: (14.91, -3.409e-03, 1.739e-02, -7.7539e-03, -9.3537e-05, 3.5747e-04, 0.0, 0.0),
    11: (-4.1117, -6.7719e-02, 2.0486e-02, -2.3454e-03, 2.7762e-04, 0.0, 0.0, 0.0),
    12: (8.3361, -2.0228e-02, 1.8939e-03, 1.4132e-04, -4.8385e-05, 0.0, 0.0, 0.0),
    13: (-1.3349, -2.3586e-03, -9.6772e-05, -7.9669e-06, 9.4174e-07, 0.0, 0.0, 0.0),
    14: (-0.55611, 6.5197e-04, -1.694e-04, -4.7028e-06, -3.8044e-07, 0.0, 0.0, 0.0),
    15: (-5.3898, -9.8923e-03, 2.0078e-03, -2.1103e-04, 8.7116e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10151902B1/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
