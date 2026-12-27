"""US9557530B2/embodiment-5: miniature camera lens, 6 elements, 3.55 mm, f/2.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.55 / 2.32

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.139, None),  # 1: stop
    (1.843, 0.343, (1.514, 56.8)),
    (1.744, 0.091, None),
    (1.327, 0.26, (1.544, 55.9)),
    (2.152, 0.086, None),  # 5
    (1.294, 0.204, (1.544, 55.9)),
    (1.199, 0.192, None),
    (-28.639, 0.711, (1.544, 55.9)),
    (-1.947, 0.05, None),
    (-3.506, 0.486, (1.633, 23.4)),  # 10
    (8.66, 0.28, None),
    (1.258, 0.819, (1.535, 55.7)),
    (1.304, 0.3, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.757, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.3849, -4.6543e-02, 6.2987e-02, -2.4029e-01, 5.4912e-01, -7.4216e-01, 3.2049e-01, 0.0),
    3: (-7.9572, -1.1944e-01, -1.5403e-01, -5.701e-02, 4.3849e-01, -6.346e-01, 2.4876e-01, 0.0),
    4: (-2.7565, 7.0433e-03, -8.7082e-02, -2.9388e-01, -4.6186e-02, 2.6966e-01, -1.9897e-01, 0.0),
    5: (3.5833, -1.5574e-01, 4.34e-01, -1.0701e+00, 4.1111e-01, 8.7231e-01, -7.9116e-01, 0.0),
    6: (-0.039988, -5.5274e-01, 2.4644e-01, -6.5975e-01, 1.4427e+00, -8.9361e-01, 5.4804e-02, 0.0),
    7: (-5.6351, 1.2611e-01, -7.5362e-01, 1.389e+00, -1.4029e+00, 8.2849e-01, -2.6101e-01, 0.0),
    8: (-10.834, 8.5749e-02, -5.9867e-02, 3.2292e-01, -7.0747e-01, 8.0248e-01, -4.5328e-01, 7.7647e-02),
    9: (-1.0067, -5.8589e-01, 1.5796e+00, -3.0255e+00, 3.7494e+00, -2.6604e+00, 9.6093e-01, -1.2206e-01),
    10: (-39.328, -8.4811e-01, 2.1574e+00, -3.9771e+00, 4.8839e+00, -3.5243e+00, 1.3176e+00, -1.9756e-01),
    11: (-2.4664, -6.496e-01, 1.2294e+00, -1.5933e+00, 1.3715e+00, -6.9224e-01, 1.8389e-01, -1.9912e-02),
    12: (-0.68646, -6.6802e-01, 5.9956e-01, -4.9153e-01, 2.8246e-01, -9.6393e-02, 1.7545e-02, -1.3262e-03),
    13: (-1.1558, -2.7852e-01, 1.5701e-01, -7.113e-02, 2.2019e-02, -4.3236e-03, 4.8254e-04, -2.3172e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557530B2/embodiment-5")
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
