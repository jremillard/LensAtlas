"""US10185128B2/embodiment-4: miniature camera lens, 5 elements, 2.95 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.95 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.271, None),  # 1: stop
    (1.324, 0.471, (1.545, 56.1)),
    (6.099, 0.038, None),
    (3.899, 0.22, (1.661, 20.3)),
    (2.607, 0.172, None),  # 5
    (INF, 0.187, None),
    (10.848, 0.269, (1.661, 20.3)),
    (4.833, 0.11, None),
    (-3.733, 0.89, (1.544, 56)),
    (-0.691, 0.036, None),  # 10
    (-200.0, 0.513, (1.544, 56)),
    (0.8, 0.5, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.398, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.0662, 1.8993e-01, 1.3195e-01, -9.3714e-01, 2.181e+00, -2.3087e+00, 8.2003e-01, 0.0),
    3: (-62.771, -4.4225e-01, 1.744e+00, -3.7793e+00, 5.5585e+00, -5.8281e+00, 2.9299e+00, 0.0),
    4: (-90.0, -4.0415e-01, 1.6196e+00, -2.8494e+00, 2.9906e+00, -2.5467e+00, 1.6149e+00, 0.0),
    5: (-5.8708, -2.2075e-01, 5.9354e-01, -4.1414e-01, -1.1132e+00, 2.0355e+00, -6.9866e-01, 0.0),
    7: (-6.1103, -3.8377e-01, -9.0243e-01, 4.8341e+00, -1.4518e+01, 2.0208e+01, -1.0151e+01, 0.0),
    8: (-30.07, -1.7486e-01, -5.8976e-01, 2.099e+00, -3.7898e+00, 3.6282e+00, -1.2867e+00, 0.0),
    9: (-64.49, -1.4856e-02, -2.8799e-01, 8.9285e-01, -1.0629e+00, 6.9612e-01, -2.1341e-01, 0.0),
    10: (-4.3817, -4.43e-01, 9.3489e-01, -1.6171e+00, 1.807e+00, -1.0383e+00, 2.8153e-01, -2.8402e-02),
    11: (-90.0, -1.6249e-01, -1.4785e-02, 8.5219e-02, -3.7124e-02, 6.1439e-03, -3.2412e-04, -8.1583e-06),
    12: (-6.6464, -1.447e-01, 9.1027e-02, -5.1609e-02, 2.0098e-02, -4.9186e-03, 6.6483e-04, -3.7141e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10185128B2/embodiment-4")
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
