"""US8422146B1/embodiment-2: miniature camera lens, 4 elements, 2.14 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.14 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.04, None),  # 1: stop
    (1.15815, 0.365, (1.544, 55.9)),
    (41.1025, 0.266, None),
    (-3.2261, 0.22, (1.65, 21.4)),
    (28.9855, 0.199, None),  # 5
    (-1.93285, 0.511, (1.544, 55.9)),
    (-0.46779, 0.087, None),
    (-42.3593, 0.33, (1.544, 55.9)),
    (0.57613, 0.5, None),
    (INF, 0.15, (1.517, 64.2)),  # 10
    (INF, 0.214, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.525929, -3.66511e-02, -7.52672e-01, 3.72569e+00, -1.48952e+01, -2.53139e+00, -6.93975e-02, 0.0),
    3: (-29.9491, -3.3543e-01, -1.15583e+00, 1.66508e+00, -6.18533e+00, -3.41071e+00, -7.99059e+00, 0.0),
    4: (3.0, -5.26234e-01, -2.0874e+00, 1.31909e+00, 8.34227e+00, -2.35877e+00, 0.0, 0.0),
    5: (-1.0, -2.31049e-02, -6.92096e-01, -1.24144e+00, 6.40601e+00, -3.5506e+00, 0.0, 0.0),
    6: (1.52997, 1.58449e-01, 4.04609e-01, 1.76597e+00, -1.35454e+01, 2.70318e+01, -1.53108e+01, -3.84605e+00),
    7: (-3.07718, -6.05718e-01, 1.19861e+00, -9.60538e-01, 9.45543e-01, 1.5146e+00, -1.41912e+00, -9.21911e-01),
    8: (-1.0, -1.72059e-01, -4.4043e-02, 2.89331e-01, -1.61892e-01, -2.23819e-03, 2.38254e-02, -5.12763e-03),
    9: (-6.56964, -3.11352e-01, 3.26212e-01, -3.23137e-01, 2.20942e-01, -9.34469e-02, 2.07722e-02, -1.64572e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8422146B1/embodiment-2")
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
