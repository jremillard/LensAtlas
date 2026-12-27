"""US9804359B2/example-2: miniature camera lens, 6 elements, 4.1 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.1 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.79, 0.437, (1.5346, 56.1)),  # 1: stop
    (40.893, 0.032, None),
    (10.028, 0.23, (1.6355, 23.9)),
    (2.731, 0.274, None),
    (3.107, 0.25, (1.5346, 56.1)),  # 5
    (2.875, 0.084, None),
    (13.89, 1.257, (1.5346, 56.1)),
    (-3.897, 0.463, None),
    (5.658, 0.792, (1.6355, 23.9)),
    (-125.958, 0.28, None),  # 10
    (-3.7, 0.293, (1.5346, 56.1)),
    (3.431, 0.2, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.517, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.405e-03, 1.264e-02, -2.786e-02, 7.295e-03, 4.204e-03, -9.164e-03, -5.064e-03),
    2: (0.0, 1.951e-01, -4.906e-01, 5.753e-01, -3.719e-01, 9.822e-02, 3.144e-04, -7.748e-03),
    3: (0.0, 2.055e-01, -5.026e-01, 6.028e-01, -3.329e-01, 4.557e-02, 3.255e-02, -6.339e-03),
    4: (0.0, 5.235e-02, -1.032e-01, 1.52e-01, -6.042e-02, -3.983e-03, 4.823e-03, 4.121e-03),
    5: (0.0, -1.137e-01, -5.074e-02, 6.169e-02, -5.825e-02, 5.457e-02, -4.166e-02, 1.137e-02),
    6: (0.0, -8.736e-02, -1.853e-02, -4.928e-04, 1.702e-02, -1.273e-02, 2.054e-03, 1.694e-03),
    7: (0.0, 1.833e-03, 2.29e-02, -2.537e-02, 1.002e-02, -2.126e-04, 3.026e-04, -3.031e-04),
    8: (0.0, -5.047e-02, 3.146e-02, -1.525e-02, 6.97e-03, -4.417e-04, -6.395e-04, 1.348e-04),
    9: (0.0, -7.988e-02, 1.001e-02, -8.404e-03, 8.307e-04, 1.019e-03, -4.627e-04, 6.435e-05),
    10: (0.0, 1.647e-03, -1.225e-02, 1.6e-03, 2.566e-05, 8.805e-07, 1.014e-08, -1.521e-07),
    11: (0.0, -5.806e-03, 1.867e-03, 5.148e-05, 6.424e-06, -3.327e-06, 1.679e-07, 1.18e-09),
    12: (0.0, -5.529e-02, 1.079e-02, -1.311e-03, 6.495e-05, -4.44e-07, 1.105e-08, -6.683e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9804359B2/example-2")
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
