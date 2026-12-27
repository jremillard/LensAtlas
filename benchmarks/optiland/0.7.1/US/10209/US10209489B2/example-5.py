"""US10209489B2/example-5: miniature camera lens, 6 elements, 5.52 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.52 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.789, 0.737, (1.5348, 55.7)),  # 1: stop
    (-196.637, 0.022, None),
    (4.496, 0.208, (1.6422, 22.4)),
    (2.155, 0.437, None),
    (-37.9, 0.577, (1.5348, 55.7)),  # 5
    (-4.448, 0.265, None),
    (-2.063, 0.274, (1.5348, 55.7)),
    (-2.31, 0.749, None),
    (-12.374, 0.668, (1.6142, 25.6)),
    (-14.58, 0.318, None),  # 10
    (-2.624, 0.6, (1.5348, 55.7)),
    (-55.094, 0.1, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.638, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.074e-04, 6.227e-03, -7.243e-03, 4.295e-03, -2.45e-03, 1.488e-03, -2.015e-04),
    2: (0.0, -5.467e-02, 2.17e-01, -3.653e-01, 3.9e-01, -2.641e-01, 1.079e-01, -2.066e-02),
    3: (0.0, -1.513e-01, 3.339e-01, -4.448e-01, 3.721e-01, -1.624e-01, 2.829e-02, -2.367e-03),
    4: (0.0, -9.979e-02, 1.493e-01, -1.054e-01, 2.372e-02, 6.639e-02, -5.14e-02, 8.851e-03),
    5: (0.0, -3.557e-02, -5.265e-03, -2.762e-02, 5.05e-02, -4.326e-02, 2.497e-02, -5.558e-03),
    6: (0.0, -8.186e-02, 6.038e-03, -4.782e-02, -3.669e-03, 6.545e-02, -4.566e-02, 8.025e-03),
    7: (0.0, -4.361e-02, 1.141e-01, -1.659e-01, 1.236e-01, -3.433e-02, -1.62e-03, -6.826e-04),
    8: (0.0, 1.575e-02, 8.503e-02, -4.292e-02, 1.436e-02, -4.702e-03, 8.206e-04, 1.732e-05),
    9: (0.0, -1.188e-01, 1.022e-01, -5.548e-02, 1.182e-02, 4.122e-04, -9.004e-04, 1.663e-04),
    10: (0.0, -1.34e-01, 8.555e-02, -2.66e-02, 2.669e-03, 4.065e-04, -1.202e-04, 8.332e-06),
    11: (0.0, -6.785e-02, 3.889e-02, -7.508e-03, 7.403e-04, -1.123e-05, -6.447e-06, 6.128e-07),
    12: (0.0, -3.759e-03, -4.935e-03, 8.386e-04, -3.067e-05, -3.452e-06, 2.959e-07, -1.144e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10209489B2/example-5")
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
