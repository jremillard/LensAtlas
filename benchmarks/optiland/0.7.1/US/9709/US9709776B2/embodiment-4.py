"""US9709776B2/embodiment-4: miniature camera lens, 6 elements, 5.58 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.58 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4, None),  # 1: stop
    (1.546, 0.815, (1.544, 55.9)),
    (14.091, 0.155, None),
    (9.543, 0.205, (1.639, 23.5)),
    (2.611, 0.371, None),  # 5
    (-11.347, 0.205, (1.639, 23.5)),
    (-29.285, 0.152, None),
    (15.165, 1.3, (1.544, 55.9)),
    (-11.051, 0.849, None),
    (10.518, 0.414, (1.544, 55.9)),  # 10
    (2.048, 0.117, None),
    (-186.178, 0.842, (1.639, 23.5)),
    (-45.93, 0.23, None),
    (INF, 0.185, (1.517, 64.2)),
    (INF, 0.083, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.047011, 1.0072e-02, -4.0708e-03, 3.4011e-02, -3.0225e-02, 1.7505e-02, 0.0, 0.0),
    3: (89.405, -1.9114e-02, 7.724e-03, 4.7162e-01, -1.0013e+00, 9.0859e-01, -3.3097e-01, 0.0),
    4: (81.022, -1.4665e-01, 3.6014e-01, 2.8994e-01, -1.6634e+00, 1.8227e+00, -7.5139e-01, 0.0),
    5: (-3.8316, -7.0331e-02, 4.9295e-01, -1.7166e-01, -3.9175e-01, 2.2188e-01, 0.0, 0.0),
    6: (69.809, -2.586e-02, 1.2732e-01, 3.0614e-01, -6.8486e-01, 5.7185e-01, -2.0705e-01, 0.0),
    7: (-90.0, 1.6955e-03, 9.301e-02, 1.597e-01, -3.6935e-01, 3.1343e-01, -1.066e-01, 0.0),
    8: (54.223, 6.9458e-04, 2.1789e-02, -2.3084e-04, 0.0, 0.0, 0.0, 0.0),
    9: (63.041, -1.7483e-02, 7.8075e-03, 6.4803e-04, 0.0, 0.0, 0.0, 0.0),
    10: (44.27, -2.1155e-01, -7.8642e-02, 1.8052e-01, -1.0363e-01, 1.4168e-02, 8.5045e-03, -2.6762e-03),
    11: (-0.3896, -2.4264e-01, 6.3585e-02, 7.3255e-02, -8.1094e-02, 3.3897e-02, -6.6183e-03, 4.9559e-04),
    12: (-90.0, -7.7637e-02, 1.5508e-01, -1.128e-01, 4.2033e-02, -8.8192e-03, 1.086e-03, -7.3663e-05),
    13: (-90.0, -9.7173e-02, 1.2805e-01, -7.5323e-02, 2.4102e-02, -4.4341e-03, 4.4537e-04, -1.9787e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9709776B2/embodiment-4")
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
