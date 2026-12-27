"""US10935760B2/embodiment-1: miniature camera lens, 7 elements, 4.54 mm, f/1.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.54 / 1.71

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.469, None),  # 1: stop
    (1.944, 0.718, (1.545, 56.1)),
    (-1118.017, 0.097, None),
    (-8.385, 0.3, (1.669, 19.5)),
    (-36.333, 0.034, None),  # 5
    (31.755, 0.26, (1.634, 23.8)),
    (7.059, 0.128, None),
    (INF, 0.21, None),
    (8.673, 0.221, (1.614, 26)),
    (7.337, 0.174, None),  # 10
    (3.883, 0.26, (1.669, 19.5)),
    (3.181, 0.43, None),
    (4.887, 0.911, (1.544, 56)),
    (-3.763, 0.7, None),
    (-87.461, 0.332, (1.534, 55.9)),  # 15
    (1.627, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.197, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.51302, 1.0877e-02, -1.2365e-02, 1.8898e-02, -1.4245e-02, 4.9625e-03, -1.1026e-03, 0.0, 0.0, 0.0),
    3: (-0.000000013693, 8.52e-03, 8.787e-05, -7.7263e-03, 3.9025e-03, -8.6779e-04, 0.0, 0.0, 0.0, 0.0),
    4: (11.266, 4.7629e-02, -3.1256e-02, 3.5631e-02, -3.314e-02, 1.9085e-02, -3.9596e-03, 0.0, 0.0, 0.0),
    5: (90.0, 3.973e-02, -4.6802e-02, 1.4412e-02, 7.4957e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (2.8957, 1.9306e-02, -4.4596e-02, 1.5527e-02, 8.4175e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-78.601, 3.9542e-02, -1.1649e-02, -5.1735e-03, -1.1303e-02, 2.5652e-02, -1.2963e-02, 0.0, 0.0, 0.0),
    9: (30.798, -9.6061e-02, 1.992e-01, -5.2004e-01, 5.9934e-01, -3.8278e-01, 9.678e-02, 0.0, 0.0, 0.0),
    10: (17.941, -2.1138e-01, 4.2265e-01, -7.2693e-01, 6.6895e-01, -3.4866e-01, 7.8807e-02, 0.0, 0.0, 0.0),
    11: (-86.556, -2.0554e-01, 1.7584e-01, -7.3632e-02, -1.3209e-02, 2.3591e-02, -6.0632e-03, 0.0, 0.0, 0.0),
    12: (-43.108, -1.5538e-01, 1.1143e-01, -5.3636e-02, 2.4362e-02, -8.768e-03, 1.7743e-03, -1.4811e-04, 0.0, 0.0),
    13: (-1.6222, -2.3849e-02, -8.3401e-03, 1.1212e-02, -5.03e-03, 9.972e-04, -8.0668e-05, -6.7118e-07, 4.7604e-07, -1.9966e-08),
    14: (-34.556, -2.4245e-02, 2.277e-02, -1.6756e-02, 1.0231e-02, -3.9473e-03, 8.9683e-04, -1.1825e-04, 8.4058e-06, -2.4924e-07),
    15: (90.0, -2.2988e-01, 1.3257e-01, -5.1445e-02, 1.4831e-02, -2.9495e-03, 3.7903e-04, -2.9746e-05, 1.2934e-06, -2.3878e-08),
    16: (-8.3694, -1.0598e-01, 6.0031e-02, -2.4221e-02, 6.8406e-03, -1.3192e-03, 1.6633e-04, -1.295e-05, 5.6071e-07, -1.0277e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10935760B2/embodiment-1")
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
