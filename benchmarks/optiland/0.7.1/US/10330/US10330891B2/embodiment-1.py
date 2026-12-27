"""US10330891B2/embodiment-1: wide-angle lens, 6 elements, 2.55 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.55 / 2.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.706, 0.41, (1.544, 55.9)),  # 1
    (3.524, 0.115, None),
    (INF, 0.086, None),  # 3: stop
    (-10.627, 0.375, (1.544, 55.9)),
    (-2.167, 0.03, None),  # 5
    (10.245, 0.253, (1.66, 20.4)),
    (3.863, 0.124, None),
    (5.209, 0.31, (1.544, 55.9)),
    (2.872, 0.177, None),
    (-2.083, 0.769, (1.544, 55.9)),  # 10
    (-0.75, 0.04, None),
    (2.671, 0.65, (1.639, 23.5)),
    (0.895, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.146, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.21503, 1.1821e-02, -2.054e-01, 5.7854e-01, -1.1254e+00, 6.4609e-01, 0.0, 0.0),
    2: (-41.194, 5.2079e-02, -1.9113e-01, -5.2187e-01, 8.2953e-01, 0.0, 0.0, 0.0),
    4: (28.63, -1.0225e-01, -1.2111e-01, -6.3395e-01, 1.1538e+00, 0.0, 0.0, 0.0),
    5: (-3.029, -4.3988e-01, 5.5237e-01, -8.0659e-01, -4.1537e-01, 1.7554e+00, 0.0, 0.0),
    6: (-80.646, -3.9665e-01, 3.507e-01, -1.0721e+00, 1.2561e+00, -1.1404e+00, 0.0, 0.0),
    7: (-42.57, -7.988e-02, -3.2864e-01, 8.9033e-01, -1.7592e+00, 1.8516e+00, -7.3046e-01, 0.0),
    8: (-27.75, -5.2751e-01, 8.5435e-01, -3.133e+00, 5.7928e+00, -4.4041e+00, 1.1877e+00, 0.0),
    9: (-52.152, -2.2104e-01, 5.8019e-01, -1.7138e+00, 2.7937e+00, -2.2632e+00, 6.7015e-01, 0.0),
    10: (-0.25511, -1.6243e-01, 9.8539e-01, -2.3748e+00, 4.128e+00, -4.2626e+00, 2.1576e+00, -4.1133e-01),
    11: (-1.3586, -6.4929e-02, 3.2264e-01, -9.7532e-01, 1.2893e+00, -8.037e-01, 2.4447e-01, -2.955e-02),
    12: (-89.787, 5.5725e-02, -2.3245e-01, 2.0188e-01, -7.972e-02, 8.4974e-03, 2.1875e-03, -4.2083e-04),
    13: (-5.3378, -5.8715e-02, -2.7284e-03, 1.3158e-02, -5.8094e-03, 1.1667e-03, -1.1754e-04, 4.8616e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10330891B2/embodiment-1")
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
