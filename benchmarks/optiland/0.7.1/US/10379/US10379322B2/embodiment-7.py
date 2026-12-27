"""US10379322B2/embodiment-7: miniature camera lens, 5 elements, 9.13 mm, f/2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 9.13 / 2.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 2.6, None),  # 1
    (INF, 2.8, None),
    (2.765, 0.737, (1.545, 56.1)),
    (5.533, 0.301, None),
    (INF, 0.223, None),  # 5: stop
    (-6.682, 0.289, (1.639, 23.3)),
    (3.093, 0.247, None),
    (INF, 0.1, None),
    (2.922, 0.549, (1.66, 20.4)),
    (13.026, 0.04, None),  # 10
    (6.057, 0.85, (1.544, 56)),
    (-2.616, 0.04, None),
    (3.57, 0.467, (1.566, 37.4)),
    (1.411, 2.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 4.268, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.58892, -4.8943e-04, 3.6283e-03, -2.9523e-03, 8.267e-04, -1.6549e-04, 0.0, 0.0),
    4: (-25.732, 1.5365e-02, -1.0973e-03, 1.0902e-03, -1.5977e-03, 2.3214e-04, 0.0, 0.0),
    6: (-67.401, -1.14e-01, 1.3924e-01, -8.2449e-02, 2.6749e-02, -4.5572e-03, 3.1682e-04, 0.0),
    7: (-8.9403, -1.2692e-01, 1.2796e-01, -5.4216e-02, 5.7985e-03, 3.0871e-03, -1.0464e-03, 9.3658e-05),
    9: (-2.5268, -4.6173e-02, -1.8703e-03, 2.4744e-02, -1.5414e-02, 4.3306e-03, -5.453e-04, 1.8787e-05),
    10: (23.762, 3.5418e-02, -1.1826e-01, 1.2621e-01, -6.8407e-02, 2.0571e-02, -3.2943e-03, 2.2051e-04),
    11: (-34.858, 7.6656e-02, -1.4888e-01, 1.3983e-01, -6.7971e-02, 1.7235e-02, -2.2976e-03, 1.3872e-04),
    12: (-23.045, 9.87e-03, -7.984e-02, 1.0282e-01, -6.2976e-02, 1.9852e-02, -3.1915e-03, 2.0965e-04),
    13: (-15.149, 4.2816e-02, -1.74e-01, 2.2444e-01, -1.5587e-01, 5.9356e-02, -1.167e-02, 9.2854e-04),
    14: (-6.7755, 7.4467e-02, -1.3763e-01, 1.5017e-01, -1.0365e-01, 4.2339e-02, -9.2608e-03, 8.3402e-04),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 6, 3: 9, 4: 11, 5: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10379322B2/embodiment-7")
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
