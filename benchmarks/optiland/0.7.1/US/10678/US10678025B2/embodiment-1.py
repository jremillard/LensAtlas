"""US10678025B2/embodiment-1: wide-angle lens, 7 elements, 3.16 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.16 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (158.157, 0.567, (1.534, 55.9)),  # 1
    (-18.933, 0.177, None),
    (2.025, 0.234, (1.669, 19.5)),
    (1.885, 0.235, None),
    (INF, 0.045, None),  # 5: stop
    (-45.644, 0.809, (1.544, 56)),
    (-1.408, 0.047, None),
    (4.496, 0.271, (1.66, 20.4)),
    (2.351, 0.583, None),
    (-1.942, 0.826, (1.544, 56)),  # 10
    (-0.822, 0.03, None),
    (-3.885, 0.394, (1.582, 30.2)),
    (-1435.341, 0.077, None),
    (1.974, 0.37, (1.544, 56)),
    (0.846, 0.55, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.423, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (20.0, 2.7873e-02, -8.7744e-03, 2.8793e-03, -8.1547e-04, 1.0569e-04, -4.996e-06, 0.0),
    2: (-61.139, 1.4104e-02, -7.3079e-03, 1.5474e-03, -2.3336e-04, 1.5712e-05, 0.0, 0.0),
    3: (-7.069, -2.5131e-02, -1.0386e-01, 4.9355e-02, 5.1236e-02, -2.6645e-02, 0.0, 0.0),
    4: (-5.1105, -2.7004e-02, -5.9461e-02, -2.2357e-02, 1.5098e-01, 0.0, 0.0, 0.0),
    6: (-98.569, -7.0216e-02, -4.1366e-02, -7.0742e-02, -5.0884e-02, 0.0, 0.0, 0.0),
    7: (-0.9347, -6.7755e-02, 8.7265e-02, -3.4976e-01, 4.0691e-01, -2.063e-01, 0.0, 0.0),
    8: (-2.4926, -1.3797e-01, 1.6648e-01, -2.0573e-01, 1.6818e-01, -7.3799e-02, 1.319e-02, 0.0),
    9: (-9.702, -6.7612e-02, 9.1266e-02, -8.6679e-02, 5.2329e-02, -1.7163e-02, 2.3952e-03, 0.0),
    10: (-3.2095, -1.1572e-01, 8.0259e-02, -2.053e-02, 5.7096e-02, -5.2832e-02, 1.8739e-02, -2.3637e-03),
    11: (-3.6697, -2.4088e-01, 3.2143e-01, -3.2025e-01, 1.9662e-01, -5.9078e-02, 7.1682e-03, -1.2583e-04),
    12: (1.8923, 1.7159e-01, -5.232e-02, -3.724e-02, 3.8657e-02, -1.4824e-02, 2.7197e-03, -1.9656e-04),
    13: (-97.199, 1.2326e-01, -8.6529e-02, 3.0478e-02, -6.6829e-03, 8.6325e-04, -5.6235e-05, 1.1825e-06),
    14: (-4.1236, -9.0466e-02, 1.7272e-02, -3.0195e-03, 1.3086e-03, -3.3174e-04, 3.677e-05, -1.4895e-06),
    15: (-4.1385, -7.0944e-02, 2.7213e-02, -9.0703e-03, 2.0066e-03, -2.5708e-04, 1.724e-05, -4.69e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10678025B2/embodiment-1")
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
