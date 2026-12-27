"""US10641991B2/example-4: miniature camera lens, 6 elements, 4.98 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.98 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.855, 0.655, (1.5348, 55.7)),  # 1: stop
    (-66.577, 0.026, None),
    (5.152, 0.191, (1.6422, 22.4)),
    (2.219, 0.432, None),
    (18.642, 0.688, (1.5348, 55.7)),  # 5
    (-8.756, 0.272, None),
    (-2.5, 0.436, (1.5348, 55.7)),
    (-1.884, 0.476, None),
    (58.596, 0.699, (1.6142, 25.6)),
    (11.357, 0.373, None),  # 10
    (-2.641, 0.6, (1.5348, 55.7)),
    (-55.625, 0.1, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.587, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 7.841e-04, 7.682e-03, -6.835e-03, 4.289e-03, -2.449e-03, 1.571e-03, 8.575e-07),
    2: (0.0, -4.886e-02, 2.163e-01, -3.662e-01, 3.9e-01, -2.636e-01, 1.083e-01, -2.081e-02),
    3: (0.0, -1.475e-01, 3.35e-01, -4.45e-01, 3.714e-01, -1.629e-01, 2.831e-02, -1.803e-03),
    4: (0.0, -1.039e-01, 1.504e-01, -1.06e-01, 2.238e-02, 6.501e-02, -5.158e-02, 9.542e-03),
    5: (0.0, -4.817e-02, -7.479e-03, -2.708e-02, 5.085e-02, -4.343e-02, 2.453e-02, -5.828e-03),
    6: (0.0, -8.298e-02, 2.853e-03, -4.939e-02, -3.556e-03, 6.623e-02, -4.494e-02, 8.469e-03),
    7: (0.0, -3.202e-02, 1.096e-01, -1.697e-01, 1.236e-01, -3.331e-02, -8.56e-04, 2.205e-04),
    8: (0.0, 2.788e-02, 8.667e-02, -4.254e-02, 1.436e-02, -4.739e-03, 7.952e-04, 4.294e-06),
    9: (0.0, -1.128e-01, 1.029e-01, -5.579e-02, 1.171e-02, 3.951e-04, -9.043e-04, 1.654e-04),
    10: (0.0, -1.451e-01, 8.604e-02, -2.652e-02, 2.675e-03, 4.052e-04, -1.204e-04, 8.3e-06),
    11: (0.0, -6.164e-02, 3.899e-02, -7.536e-03, 7.322e-04, -1.169e-05, -6.507e-06, 6.17e-07),
    12: (0.0, 5.583e-03, -4.893e-03, 7.963e-04, -3.229e-05, -3.434e-06, 3.309e-07, -8.509e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10641991B2/example-4")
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
