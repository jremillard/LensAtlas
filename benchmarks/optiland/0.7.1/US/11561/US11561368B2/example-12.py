"""US11561368B2/example-12: miniature camera lens, 9 elements, 5.59 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.59 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.275, 0.459, (1.5443, 55.9)),  # 1: stop
    (2.206, 0.081, None),
    (2.36, 0.578, (1.5443, 55.9)),
    (48.1, 0.03, None),
    (8.826, 0.25, (1.6707, 19.2)),  # 5
    (3.656, 0.418, None),
    (17.091, 0.405, (1.5443, 55.9)),
    (178.816, 0.144, None),
    (144.575, 0.351, (1.5443, 55.9)),
    (33.08, 0.11, None),  # 10
    (-33.296, 0.4, (1.5443, 55.9)),
    (-84.496, 0.315, None),
    (33.865, 0.576, (1.5443, 55.9)),
    (-3.592, 0.032, None),
    (11.166, 0.513, (1.6707, 19.2)),  # 15
    (6.247, 0.542, None),
    (8.457, 0.695, (1.5443, 55.9)),
    (2.193, 0.35, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.591, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.021, -9.377e-04, 7.218e-03, -8.896e-03, 7.074e-03, -3.518e-03, 7.966e-04, -7.397e-05),
    2: (-2.666, -2.865e-02, -8.234e-03, -1.957e-04, 1.154e-03, -3.113e-04, 6.385e-04, -2.098e-04),
    3: (-0.06515, -4.825e-02, -1.309e-02, 2.041e-03, 5.716e-04, 1.768e-03, -3.239e-04, -3.76e-05),
    4: (0.0, 4.659e-03, -9.071e-03, 1.017e-03, 3.64e-03, -1.963e-03, 2.879e-04, 1.142e-04),
    5: (-15.75, 1.207e-03, 8.019e-03, -8.622e-03, 4.874e-03, -3.34e-03, 1.764e-03, -3.285e-04),
    6: (-1.742, -1.781e-03, 1.255e-02, -6.562e-03, -1.118e-04, 1.275e-03, 3.792e-04, -2.569e-04),
    7: (122.7, -2.375e-02, -1.42e-02, 7.645e-03, -4.194e-03, -1.005e-03, 1.554e-03, -2.579e-04),
    8: (0.0, -3.7e-02, -1.083e-02, 1.687e-03, -1.702e-03, 6.884e-04, 6.299e-05, 1.866e-05),
    9: (-92360.0, -3.683e-02, -1.867e-02, 1.231e-02, -3.78e-03, -1.336e-03, 1.413e-03, -2.955e-04),
    10: (0.0, -4.939e-02, -1.286e-02, 2.987e-03, -4.072e-04, 6.028e-04, -1.432e-04, 1.331e-06),
    11: (0.0, -6.643e-02, 1.146e-03, -8.499e-04, 2.004e-03, -3.293e-04, 7.632e-05, -1.545e-05),
    12: (0.0, -5.235e-02, -1.063e-02, 1.868e-02, -8.026e-03, 1.79e-03, -2.305e-04, 1.64e-05),
    13: (-166.1, 1.048e-02, -1.574e-02, 5.954e-03, -1.994e-03, 4.887e-04, -8.024e-05, 4.829e-06),
    14: (-9.189, 4.011e-02, -1.47e-02, -3.636e-04, 1.203e-03, -2.642e-04, 2.121e-05, -5.131e-07),
    15: (0.0, 1.678e-02, -2.462e-02, 8.969e-03, -2.007e-03, 2.825e-04, -2.208e-05, 6.571e-07),
    16: (-0.4702, -7.664e-03, -1.12e-02, 4.287e-03, -8.276e-04, 9.106e-05, -5.335e-06, 1.245e-07),
    17: (-71.64, -4.945e-02, -3.76e-03, 3.705e-03, -6.113e-04, 4.593e-05, -1.647e-06, 2.217e-08),
    18: (-5.154, -3.691e-02, 6.303e-03, -7.13e-04, 5.233e-05, -2.409e-06, 6.476e-08, -8.122e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11561368B2/example-12")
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
