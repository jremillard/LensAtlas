"""US10466444B2/embodiment-3: miniature camera lens, 6 elements, 7.48 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.48 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.831, None),  # 1: stop
    (1.992, 1.188, (1.545, 56.1)),
    (-9.293, 0.06, None),
    (13.932, 0.22, (1.669, 19.5)),
    (4.136, 0.213, None),  # 5
    (6.038, 0.454, (1.544, 56)),
    (4.598, 0.36, None),
    (INF, 0.303, None),
    (73.402, 0.25, (1.584, 28.2)),
    (2.55, 1.469, None),  # 10
    (-3.908, 0.26, (1.544, 56)),
    (12.623, 0.064, None),
    (35.791, 0.724, (1.669, 19.5)),
    (-3.801, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.418, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.046241, -1.2531e-03, -1.0873e-03, -9.2024e-05, -1.567e-04, 4.2031e-05, 0.0, 0.0),
    3: (-98.744, -2.2248e-02, 9.8951e-02, -7.2261e-02, 2.4139e-02, -3.1295e-03, 0.0, 0.0),
    4: (40.098, -1.6038e-01, 3.3775e-01, -2.3366e-01, 7.8178e-02, -1.1032e-02, 0.0, 0.0),
    5: (1.9383, -1.9285e-01, 4.0542e-01, -2.3655e-01, 5.852e-02, -6.4486e-03, 0.0, 0.0),
    6: (15.357, -3.8109e-02, 2.3032e-01, -1.8763e-01, 7.3378e-02, -1.3921e-02, 0.0, 0.0),
    7: (-90.714, 8.0531e-02, -8.3367e-02, 2.6737e-02, -1.0571e-02, 2.3386e-03, 0.0, 0.0),
    9: (90.0, -2.264e-01, -3.9377e-02, 3.0868e-01, -5.5767e-01, 4.7406e-01, -1.5612e-01, 0.0),
    10: (3.0479, -1.3421e-01, -4.7079e-02, 5.2289e-01, -8.6929e-01, 7.2376e-01, -2.4121e-01, 0.0),
    11: (-19.777, -7.3181e-02, -2.3142e-02, 5.1423e-02, -1.9209e-02, 3.7452e-04, 1.0473e-03, -1.4429e-04),
    12: (47.712, -1.5856e-02, -6.7974e-02, 5.7764e-02, -2.5075e-02, 6.3794e-03, -1.0722e-03, 8.6149e-05),
    13: (-74.525, 1.9543e-02, -1.0555e-02, 5.732e-03, -1.5766e-03, 2.7772e-04, -1.3926e-05, -2.516e-06),
    14: (-23.129, -6.2252e-02, 3.6464e-02, 5.3231e-04, -9.2391e-03, 4.3303e-03, -7.8641e-04, 4.9753e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10466444B2/embodiment-3")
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
