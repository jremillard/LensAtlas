"""US10215962B2/embodiment-2: miniature camera lens, 6 elements, 1.39 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.39 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.658, 0.8, (1.545, 56)),  # 1
    (0.835, 2.339, None),
    (-9.801, 0.626, (1.66, 20.4)),
    (-5.149, 0.247, None),
    (-3.337, 1.419, (1.639, 23.3)),  # 5
    (-2.018, -0.206, None),
    (INF, 0.378, None),  # 7: stop
    (4.439, 1.457, (1.544, 55.9)),
    (-1.523, 0.035, None),
    (-1.164, 0.58, (1.66, 20.4)),  # 10
    (18.452, 0.08, None),
    (1.999, 2.346, (1.544, 55.9)),
    (-3.837, 0.946, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.538, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.0385, -3.9619e-03, 2.8785e-04, -7.8539e-06, 8.5236e-08, 0.0, 0.0, 0.0),
    2: (-1.0675, 1.8247e-02, 2.9177e-02, -5.9018e-03, 0.0, 0.0, 0.0, 0.0),
    3: (19.867, -1.2007e-02, -1.6987e-02, 6.2015e-03, 2.792e-03, -9.3763e-04, -5.2374e-06, 0.0),
    4: (-6.667, 3.5086e-02, -4.6281e-02, 6.1397e-02, -4.3714e-02, 1.7218e-02, -7.1921e-04, 0.0),
    5: (-26.244, -5.1841e-02, 4.7398e-02, -8.557e-02, 6.4952e-02, -2.295e-02, 0.0, 0.0),
    6: (-8.0697, -1.4821e-01, 1.0938e-01, -9.4372e-02, 5.2344e-02, -1.2634e-02, 0.0, 0.0),
    8: (-90.0, 5.8156e-02, -1.492e-01, 1.7258e-01, -1.1343e-01, 2.9561e-02, 0.0, 0.0),
    9: (-0.45083, -3.6309e-01, 7.5131e-01, -6.9602e-01, 3.4306e-01, -8.9659e-02, 1.0127e-02, 0.0),
    10: (-1.5262, -9.813e-02, 3.1536e-01, -2.8602e-01, 9.9256e-02, -8.7764e-03, -1.1213e-03, 0.0),
    11: (-0.44458, 1.1749e-01, -1.1541e-01, 7.4246e-02, -3.3473e-02, 9.3933e-03, -1.4594e-03, 9.5902e-05),
    12: (-9.0744, 4.058e-03, -2.2548e-03, 2.5102e-03, -1.1468e-03, 2.7952e-04, -3.628e-05, 1.966e-06),
    13: (-4.9872, -4.6698e-02, 1.5672e-02, -2.6099e-03, -1.9762e-04, 2.1584e-04, -3.7361e-05, 2.0433e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10215962B2/embodiment-2")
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
