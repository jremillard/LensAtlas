"""US10324272B2/embodiment-4: miniature camera lens, 7 elements, 6.14 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.14 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.626, None),  # 1: stop
    (1.658, 1.143, (1.544, 55.9)),
    (18.459, 0.162, None),
    (10.137, 0.221, (1.639, 23.5)),
    (2.562, 0.409, None),  # 5
    (8.296, 0.278, (1.544, 55.9)),
    (9.14, 0.209, None),
    (-22.557, 0.343, (1.515, 56.5)),
    (-8.346, 0.075, None),
    (-9.965, 1.385, (1.639, 23.5)),  # 10
    (-15.58, 0.527, None),
    (-11.655, 0.22, (1.544, 55.9)),
    (4.081, 0.128, None),
    (-89.561, 0.572, (1.639, 23.5)),
    (-19.257, 0.25, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.174, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.10876, 6.3881e-03, -5.4449e-03, 1.5028e-02, -1.06e-02, 3.6702e-03, 0.0, 0.0),
    3: (90.0, -1.9993e-02, -5.1561e-03, 2.0517e-01, -3.3532e-01, 2.3554e-01, -6.4952e-02, 0.0),
    4: (-73.778, -1.0355e-01, 1.9674e-01, 1.28e-01, -5.5308e-01, 4.872e-01, -1.5671e-01, 0.0),
    5: (-1.7184, -4.6342e-02, 2.8592e-01, -6.4955e-02, -1.2908e-01, 6.8372e-02, 0.0, 0.0),
    6: (32.928, -1.1821e-02, 6.6552e-02, 1.225e-01, -2.3644e-01, 1.5028e-01, -4.0064e-02, 0.0),
    7: (58.938, -2.4966e-02, 4.8491e-02, 6.5103e-02, -1.2279e-01, 8.4166e-02, -2.585e-02, 0.0),
    8: (-90.0, -2.8876e-02, 1.4085e-02, 8.9669e-03, -2.9797e-04, 2.5609e-03, -8.8732e-07, 0.0),
    9: (-3.509, 5.7925e-03, -5.0037e-03, -7.4716e-04, -1.0889e-03, -7.5758e-04, -3.0188e-04, -3.5363e-04),
    10: (57.86, 7.7652e-03, 2.5649e-03, -1.1179e-03, -1.5413e-04, 2.9055e-04, 1.4403e-04, 8.6976e-05),
    11: (53.515, -1.2043e-02, 2.6457e-03, 3.0671e-03, 3.6669e-04, -1.9339e-05, 5.4237e-05, 0.0),
    12: (-23.048, -1.4465e-01, -2.6528e-02, 7.935e-02, -3.5411e-02, 3.238e-03, 1.6363e-03, 0.0),
    13: (2.4639, -1.7809e-01, 3.9035e-02, 3.1721e-02, -2.7526e-02, 8.8173e-03, -1.3804e-03, -8.9058e-06),
    14: (-90.0, -1.0784e-01, 9.5724e-02, -4.9281e-02, 1.3939e-02, -2.3315e-03, 2.2581e-04, 0.0),
    15: (87.644, -8.8005e-02, 7.0134e-02, -3.2158e-02, 8.0717e-03, -1.165e-03, 9.2009e-05, -3.2249e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10324272B2/embodiment-4")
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
