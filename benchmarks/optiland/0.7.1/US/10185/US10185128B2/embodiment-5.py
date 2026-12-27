"""US10185128B2/embodiment-5: miniature camera lens, 5 elements, 3.4 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.4 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.202, None),  # 1: stop
    (1.602, 0.598, (1.544, 55.9)),
    (7.753, 0.013, None),
    (INF, 0.016, None),
    (6.393, 0.23, (1.66, 20.4)),  # 5
    (3.767, 0.364, None),
    (3.878, 0.25, (1.66, 20.4)),
    (2.845, 0.22, None),
    (-5.101, 1.028, (1.544, 55.9)),
    (-0.839, 0.104, None),  # 10
    (-100.0, 0.562, (1.535, 55.8)),
    (0.941, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.465, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-6.5226, 1.8007e-01, -1.6642e-01, 9.1198e-02, -8.6744e-03, -7.5908e-02, 0.0, 0.0),
    3: (8.3642, -5.7225e-01, 2.1145e+00, -3.9147e+00, 3.1965e+00, -9.9974e-01, 0.0, 0.0),
    5: (15.385, -5.3445e-01, 2.2723e+00, -3.8667e+00, 2.9783e+00, -8.2763e-01, 0.0, 0.0),
    6: (-99.0, 7.5084e-02, 1.288e-01, 1.7873e-01, -6.0909e-01, 4.0118e-01, 0.0, 0.0),
    7: (-99.0, -2.1363e-01, -2.2063e-01, 4.3365e-01, -5.5496e-01, 2.9259e-01, 0.0, 0.0),
    8: (-6.1187, -2.7587e-01, 1.4074e-01, -1.3347e-01, 7.8026e-02, 3.1886e-03, 0.0, 0.0),
    9: (-14.666, -3.1348e-02, 3.0044e-02, -1.5692e-01, 1.8549e-01, -6.0982e-02, 0.0, 0.0),
    10: (-0.87893, 3.7357e-01, -5.8481e-01, 7.4865e-01, -6.6382e-01, 3.6918e-01, -1.0816e-01, 1.2521e-02),
    11: (-99.0, -9.8532e-02, -1.1329e-04, 1.5566e-02, -2.7144e-03, -4.1174e-04, 1.4728e-04, -1.053e-05),
    12: (-6.0791, -7.5817e-02, 2.8374e-02, -8.7444e-03, 1.6822e-03, -1.6667e-04, 4.4156e-06, 2.9667e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10185128B2/embodiment-5")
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
