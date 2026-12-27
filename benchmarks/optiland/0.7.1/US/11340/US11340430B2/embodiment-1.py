"""US11340430B2/embodiment-1: miniature camera lens, 9 elements, 6.17 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.17 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.588, None),  # 1: stop
    (1.825, 0.6, (1.544, 56)),
    (4.92, 0.035, None),
    (4.65, 0.469, (1.544, 56)),
    (-10.54, 0.035, None),  # 5
    (-9.781, 0.3, (1.614, 26)),
    (-110.999, 0.035, None),
    (26.779, 0.22, (1.633, 23.4)),
    (4.537, 0.249, None),
    (5.649, 0.265, (1.566, 37.4)),  # 10
    (3.406, 0.132, None),
    (INF, 0.33, None),
    (34.24, 0.26, (1.669, 19.4)),
    (6.473, 0.117, None),
    (30.108, 0.28, (1.633, 23.4)),  # 15
    (-5.896, 0.516, None),
    (11443.228, 0.3, (1.544, 56)),
    (3.204, 0.403, None),
    (-32.425, 0.605, (1.669, 19.4)),
    (-34.163, 0.3, None),  # 20
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.341, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.16793, -1.3041e-03, -1.0934e-03, 1.5592e-03, -1.9917e-03, 1.094e-03, -3.1815e-04, 0.0),
    3: (0.0, 4.0322e-03, -3.0686e-02, 8.427e-02, -1.031e-01, 6.8342e-02, -2.464e-02, 3.7822e-03),
    4: (0.0, 6.1661e-03, -4.697e-02, 1.1338e-01, -1.4059e-01, 9.5747e-02, -3.4746e-02, 5.3305e-03),
    5: (0.0, -3.481e-03, -4.3724e-02, 1.6017e-01, -2.4696e-01, 2.0272e-01, -8.5562e-02, 1.456e-02),
    6: (0.0, -6.8672e-03, 3.0033e-03, 8.3513e-02, -1.8767e-01, 1.7689e-01, -8.0436e-02, 1.4446e-02),
    7: (90.0, -2.6456e-02, 1.6704e-01, -3.3425e-01, 3.1555e-01, -1.4899e-01, 2.8373e-02, 0.0),
    8: (90.0, -1.6636e-02, 1.7327e-01, -3.0664e-01, 3.4115e-01, -1.851e-01, 3.7946e-02, 0.0),
    9: (-80.832, 9.0066e-02, -8.7433e-02, 2.1656e-01, -1.9265e-01, 1.4104e-01, -4.5541e-02, 0.0),
    10: (-4.6264, -1.1511e-01, 1.6017e-01, -1.666e-01, 2.0921e-01, -1.3241e-01, 3.7179e-02, 0.0),
    11: (2.6355, -1.2541e-01, 1.418e-01, -1.6573e-01, 1.198e-01, -5.3045e-02, 9.8558e-04, 0.0),
    13: (-90.0, -2.72e-01, 2.3641e-01, -5.2267e-01, 6.2974e-01, -6.3791e-01, 3.6579e-01, -7.5884e-02),
    14: (21.728, -3.9601e-01, 3.6315e-01, -4.5543e-01, 4.9388e-01, -4.1117e-01, 2.2228e-01, -4.9505e-02),
    15: (-90.0, -1.6301e-01, 5.586e-02, 1.6811e-01, -1.8889e-01, 8.6161e-02, -1.9034e-02, 1.673e-03),
    16: (-8.6774, 2.2421e-02, -5.0471e-02, 1.1346e-01, -8.7887e-02, 3.29e-02, -6.1886e-03, 4.6835e-04),
    17: (90.0, -1.0861e-01, 5.4741e-02, -5.3788e-02, 4.4537e-02, -1.9231e-02, 3.9517e-03, -3.0633e-04),
    18: (-28.333, -7.06e-02, 1.5218e-02, -1.1209e-02, 6.5934e-03, -1.7756e-03, 1.7921e-04, -2.2417e-06),
    19: (83.542, -1.0569e-01, 6.3432e-02, -5.0764e-02, 2.4963e-02, -7.1068e-03, 1.1148e-03, -7.3451e-05),
    20: (-23.015, -9.6782e-02, 4.4691e-02, -2.511e-02, 9.5726e-03, -2.1794e-03, 2.5905e-04, -1.1934e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13, 7: 15, 8: 17, 9: 19}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11340430B2/embodiment-1")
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
