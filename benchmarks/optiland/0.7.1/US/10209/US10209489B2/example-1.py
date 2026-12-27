"""US10209489B2/example-1: miniature camera lens, 6 elements, 4.95 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.95 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.822, 0.672, (1.5348, 55.7)),  # 1: stop
    (215.129, 0.036, None),
    (4.427, 0.197, (1.6422, 22.4)),
    (2.099, 0.466, None),
    (20.642, 0.637, (1.5348, 55.7)),  # 5
    (-8.523, 0.245, None),
    (-3.102, 0.477, (1.5348, 55.7)),
    (-1.797, 0.497, None),
    (-5.545, 0.632, (1.6142, 25.6)),
    (-50.095, 0.304, None),  # 10
    (-2.626, 0.6, (1.5348, 55.7)),
    (-50.199, 0.1, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.579, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.968e-04, 9.385e-03, -7.04e-03, 3.997e-03, -2.454e-03, 1.713e-03, 1.041e-04),
    2: (0.0, -4.982e-02, 2.174e-01, -3.659e-01, 3.902e-01, -2.633e-01, 1.083e-01, -2.095e-02),
    3: (0.0, -1.471e-01, 3.346e-01, -4.447e-01, 3.714e-01, -1.633e-01, 2.777e-02, -2.182e-03),
    4: (0.0, -1.017e-01, 1.539e-01, -1.045e-01, 2.251e-02, 6.478e-02, -5.225e-02, 9.219e-03),
    5: (0.0, -5.026e-02, -6.455e-03, -2.755e-02, 5.015e-02, -4.373e-02, 2.499e-02, -4.95e-03),
    6: (0.0, -8.405e-02, -1.203e-03, -5.107e-02, -3.497e-03, 6.65e-02, -4.482e-02, 8.496e-03),
    7: (0.0, -4.505e-02, 1.084e-01, -1.707e-01, 1.235e-01, -3.303e-02, -6.195e-04, 2.504e-04),
    8: (0.0, 3.144e-02, 8.787e-02, -4.221e-02, 1.442e-02, -4.726e-03, 7.987e-04, 5.678e-06),
    9: (0.0, -1.001e-01, 1.029e-01, -5.582e-02, 1.174e-02, 4.091e-04, -8.976e-04, 1.675e-04),
    10: (0.0, -1.408e-01, 8.693e-02, -2.65e-02, 2.669e-03, 4.044e-04, -1.205e-04, 8.286e-06),
    11: (0.0, -6.456e-02, 3.882e-02, -7.518e-03, 7.36e-04, -1.123e-05, -6.447e-06, 6.216e-07),
    12: (0.0, 3.172e-03, -4.995e-03, 7.965e-04, -3.215e-05, -3.387e-06, 3.331e-07, -8.286e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10209489B2/example-1")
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
