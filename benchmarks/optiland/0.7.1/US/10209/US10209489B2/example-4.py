"""US10209489B2/example-4: miniature camera lens, 6 elements, 5.08 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.08 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.839, 0.64, (1.5348, 55.7)),  # 1: stop
    (-127.657, 0.033, None),
    (5.757, 0.219, (1.6422, 22.4)),
    (2.298, 0.539, None),
    (6.078, 0.544, (1.5348, 55.7)),  # 5
    (78.934, 0.278, None),
    (-2.608, 0.507, (1.5348, 55.7)),
    (-1.884, 0.489, None),
    (-42.125, 0.69, (1.6142, 25.6)),
    (16.503, 0.363, None),  # 10
    (-2.662, 0.6, (1.5348, 55.7)),
    (-50.76, 0.1, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.541, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.4e-03, 7.938e-03, -6.804e-03, 4.267e-03, -2.469e-03, 1.567e-03, -4.231e-06),
    2: (0.0, -4.734e-02, 2.164e-01, -3.659e-01, 3.902e-01, -2.634e-01, 1.083e-01, -2.084e-02),
    3: (0.0, -1.466e-01, 3.357e-01, -4.45e-01, 3.714e-01, -1.627e-01, 2.868e-02, -1.474e-03),
    4: (0.0, -1.038e-01, 1.509e-01, -1.062e-01, 2.181e-02, 6.445e-02, -5.173e-02, 9.879e-03),
    5: (0.0, -5.313e-02, -6.693e-03, -2.627e-02, 5.136e-02, -4.336e-02, 2.433e-02, -6.096e-03),
    6: (0.0, -8.286e-02, 2.978e-03, -4.978e-02, -3.344e-03, 6.654e-02, -4.47e-02, 8.645e-03),
    7: (0.0, -2.631e-02, 1.073e-01, -1.701e-01, 1.234e-01, -3.316e-02, -8.321e-04, 2.029e-04),
    8: (0.0, 2.652e-02, 8.689e-02, -4.254e-02, 1.434e-02, -4.745e-03, 7.925e-04, 3.191e-06),
    9: (0.0, -1.111e-01, 1.029e-01, -5.581e-02, 1.17e-02, 3.931e-04, -9.049e-04, 1.654e-04),
    10: (0.0, -1.459e-01, 8.618e-02, -2.65e-02, 2.677e-03, 4.052e-04, -1.205e-04, 8.277e-06),
    11: (0.0, -6.147e-02, 3.891e-02, -7.554e-03, 7.307e-04, -1.182e-05, -6.525e-06, 6.149e-07),
    12: (0.0, 5.838e-03, -4.954e-03, 8.023e-04, -3.274e-05, -3.526e-06, 3.254e-07, -8.081e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10209489B2/example-4")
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
