"""US10782505B2/embodiment-4: miniature camera lens, 6 elements, 6.26 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.26 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.667, None),  # 1: stop
    (1.898, 0.805, (1.545, 56)),
    (11.331, 0.187, None),
    (8.128, 0.474, (1.545, 56)),
    (-12.641, 0.15, None),  # 5
    (16599.196, 0.218, (1.688, 18.7)),
    (3.373, 0.634, None),
    (24.535, 0.237, (1.544, 56)),
    (3.546, 0.712, None),
    (344.238, 0.562, (1.688, 18.7)),  # 10
    (-5.62, 0.89, None),
    (-2.692, 0.304, (1.534, 55.9)),
    (-11.444, 0.284, None),
    (INF, 0.104, (1.517, 64.2)),
    (INF, 0.351, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.3598, 2.6355e-03, 2.0717e-03, -1.3302e-03, 8.5373e-04, -3.0793e-04, 0.0, 0.0),
    3: (-0.21398, 3.5543e-03, 3.7244e-03, -8.4484e-03, 3.0485e-03, -2.3426e-04, 0.0, 0.0),
    4: (0.1735, 8.3427e-03, -4.68e-03, -1.1897e-02, 1.4505e-03, 3.6384e-03, -9.5898e-04, 0.0),
    5: (27.339, -5.4389e-02, 1.2361e-01, -1.3702e-01, 7.4817e-02, -1.9256e-02, 1.7691e-03, 0.0),
    6: (-61.664, -1.6979e-01, 4.8611e-01, -5.4333e-01, 3.3005e-01, -1.0635e-01, 1.4018e-02, 0.0),
    7: (-37.983, -6.6948e-04, 2.9328e-01, -2.5498e-01, 1.0086e-01, -5.4534e-03, 0.0, 0.0),
    8: (2.2722, -1.2411e-01, 3.1816e-01, -2.523e-01, 8.8317e-02, -2.1999e-03, -4.226e-03, 0.0),
    9: (-29.473, -2.7143e-02, 1.9384e-01, -1.2902e-01, 1.1766e-02, 2.2633e-02, -7.4942e-03, 1.5419e-05),
    10: (90.0, -5.8933e-02, -3.0433e-02, 5.4557e-02, -5.9227e-02, 3.0387e-02, -7.3523e-03, 0.0),
    11: (5.3933, -3.6384e-02, -2.4458e-02, 2.8039e-02, -2.0402e-02, 7.3223e-03, -1.2316e-03, 0.0),
    12: (-8.0952, -1.2637e-01, 3.3102e-02, 3.3174e-03, -5.9293e-03, 2.1671e-03, -3.2079e-04, 0.0),
    13: (-26.636, -1.0602e-01, 2.9077e-02, -4.3725e-03, -5.8141e-04, 4.142e-04, -8.3265e-05, 6.4073e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10782505B2/embodiment-4")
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
