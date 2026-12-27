"""US10908391B2/embodiment-10: miniature camera lens, 4 elements, 3.86 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 700.0
STOP = 3
EPD = 3.86 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.821, 0.999, (1.641, 19.4)),  # 1
    (4.577, 0.217, None),
    (INF, 0.5, None),  # 3: stop
    (-2.683, 0.249, (1.641, 19.4)),
    (-15.87, -0.096, None),  # 5
    (INF, 0.189, None),
    (5.06, 0.92, (1.641, 19.4)),
    (-5.648, 0.539, None),
    (1.496, 0.454, (1.594, 26)),
    (1.106, 0.5, None),  # 10
    (INF, 0.21, (1.508, 64.2)),
    (INF, 0.312, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-2.3356, 3.5002e-02, 5.5809e-02, -1.1341e-01, 1.3085e-01, -8.2989e-02, 2.7706e-02, -3.7744e-03, 0.0, 0.0),
    2: (-97.723, 1.1847e-01, -1.7396e-01, 2.4796e-01, -2.6801e-01, 1.9223e-01, -8.0202e-02, 1.4114e-02, 0.0, 0.0),
    4: (3.2723, -1.9435e-01, 6.7665e-01, -1.5539e+00, 2.2895e+00, -1.9304e+00, 8.6694e-01, -1.6308e-01, 0.0, 0.0),
    5: (88.509, -4.982e-01, 1.121e+00, -1.7258e+00, 1.747e+00, -9.9322e-01, 2.7836e-01, -2.6841e-02, 0.0, 0.0),
    7: (-4.2452, -3.5407e-01, 3.4634e-01, 3.2188e-01, -1.9704e+00, 3.4515e+00, -3.2514e+00, 1.7699e+00, -5.2621e-01, 6.6283e-02),
    8: (-20.578, -2.0389e-01, 2.4154e-01, -3.4543e-01, 3.9536e-01, -3.1475e-01, 1.637e-01, -5.1464e-02, 8.7471e-03, -6.1424e-04),
    9: (-6.335, -2.783e-01, 6.158e-02, 4.8413e-03, 4.0584e-03, -4.8187e-03, 1.5407e-03, -2.3829e-04, 1.8532e-05, -5.8257e-07),
    10: (-2.2912, -3.131e-01, 2.0928e-01, -1.1135e-01, 4.213e-02, -1.0555e-02, 1.6821e-03, -1.6069e-04, 8.1627e-06, -1.621e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10908391B2/embodiment-10")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
