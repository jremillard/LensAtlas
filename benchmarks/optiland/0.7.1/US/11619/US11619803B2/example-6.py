"""US11619803B2/example-6: miniature camera lens, 9 elements, 6.01 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.01 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.284, 0.946, (1.5443, 55.9)),  # 1: stop
    (13.555, 0.026, None),
    (4.707, 0.24, (1.6707, 19.2)),
    (3.246, 0.359, None),
    (-8.974, 0.283, (1.6707, 19.2)),  # 5
    (-12.118, 0.162, None),
    (10.056, 0.421, (1.5443, 55.9)),
    (-33.109, 0.061, None),
    (-60.783, 0.296, (1.6142, 25.6)),
    (-21.331, 0.364, None),  # 10
    (-4.202, 0.35, (1.5443, 55.9)),
    (-4.687, 0.15, None),
    (-2.877, 0.402, (1.6707, 19.2)),
    (-3.174, 0.03, None),
    (8.049, 0.639, (1.5443, 55.9)),  # 15
    (6.819, 0.374, None),
    (6.956, 0.941, (1.5443, 55.9)),
    (2.561, 0.25, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.645, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.2021, 1.95e-03, 1.461e-03, -2.186e-03, 2.225e-03, -1.289e-03, 3.945e-04, -5.076e-05),
    2: (0.0, -4.006e-02, 5.789e-02, -5.92e-02, 4.371e-02, -2.068e-02, 5.451e-03, -6.093e-04),
    3: (-7.661, -3.992e-02, 2.634e-02, -1.461e-02, 8.802e-03, -4.525e-03, 1.322e-03, -1.558e-04),
    4: (-10.08, 2.09e-02, -3.575e-02, 3.73e-02, -3.169e-02, 1.669e-02, -4.873e-03, 6.239e-04),
    5: (0.0, 2e-02, -8.235e-03, -3.809e-03, 2.936e-03, 5.535e-03, -3.912e-03, 6.466e-04),
    6: (0.0, 1.091e-02, -3.288e-03, 4.265e-03, -6.964e-03, 1.199e-02, -4.794e-03, 4.25e-04),
    7: (0.0, -5.107e-02, 3.087e-02, -5.122e-02, 3.654e-02, -1.691e-02, 6.491e-03, -1.386e-03),
    8: (0.0, -2e-02, -2.154e-02, -1.653e-02, 1.246e-02, 3.139e-05, -1.503e-03, 1.267e-04),
    9: (0.0, 3.827e-02, -7.645e-02, 2.349e-02, -1.071e-03, 4.438e-04, -5.938e-04, -7.794e-05),
    10: (0.0, 2.521e-02, -4.74e-02, 8.717e-03, 1.173e-03, 1.887e-04, -6.015e-04, 1.452e-04),
    11: (0.0, -2.381e-02, 6.263e-03, -1.329e-02, 2.17e-04, 1.317e-03, 3.72e-04, -1.352e-04),
    12: (0.0, -8.458e-02, 4.313e-02, -1.179e-02, -5.871e-04, 1.423e-03, -3.455e-04, 3.046e-05),
    13: (0.05131, -5.643e-02, 3.375e-02, -9.586e-03, 2.82e-03, -5.097e-04, 4.71e-05, -3.06e-06),
    14: (-2.071, -1.245e-02, 2.716e-03, -2.379e-03, 1.774e-03, -3.579e-04, 1.896e-05, 3.985e-07),
    15: (0.0, -4.426e-03, -1.284e-02, 3.735e-03, -7.67e-04, 5.601e-05, 5.478e-06, -6.563e-07),
    16: (0.0, 2.069e-03, -3.306e-03, 2.39e-04, 7.305e-05, -1.516e-05, 1.008e-06, -2.231e-08),
    17: (0.0, -6.769e-02, 1.739e-02, -1.967e-03, 8.486e-05, 1.575e-06, -2.449e-07, 5.613e-09),
    18: (-5.543, -4.031e-02, 9.921e-03, -1.855e-03, 2.171e-04, -1.523e-05, 5.9e-07, -9.61e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11619803B2/example-6")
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
