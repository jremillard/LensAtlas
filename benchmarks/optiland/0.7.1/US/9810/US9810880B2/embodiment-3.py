"""US9810880B2/embodiment-3: miniature camera lens, 6 elements, 4.99 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.99 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.422, None),  # 1: stop
    (1.733, 0.619, (1.544, 55.9)),
    (7.276, 0.11, None),
    (9.387, 0.24, (1.639, 23.5)),
    (3.199, 0.2, None),  # 5
    (INF, 0.05, None),
    (6.95, 0.253, (1.544, 55.9)),
    (12.107, 0.364, None),
    (8.51, 0.351, (1.639, 23.5)),
    (5.924, 0.494, None),  # 10
    (29.329, 1.075, (1.544, 55.9)),
    (-1.879, 0.517, None),
    (-4.064, 0.4, (1.544, 55.9)),
    (2.185, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.416, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.11936, -8.2449e-04, 1.5721e-02, -1.6845e-02, 1.0522e-02, -1.794e-04, 0.0, 0.0),
    3: (7.8221, -3.4379e-02, 5.6453e-02, -6.1367e-02, 5.5659e-02, -2.0779e-02, 0.0, 0.0),
    4: (-1.0, -6.984e-02, 1.1254e-01, -7.469e-02, 2.5242e-02, 5.0194e-03, -8.4522e-03, 0.0),
    5: (-0.59078, -3.8745e-02, 1.1688e-01, -1.0766e-01, 1.1092e-01, -7.2997e-02, 2.4443e-02, 0.0),
    7: (-30.079, -3.6812e-02, 1.1822e-02, 2.0352e-02, -9.0261e-02, 9.4774e-02, -2.9855e-02, 0.0),
    8: (-13.264, -6.0177e-02, 7.9236e-02, -9.6107e-02, 5.3913e-02, -9.0117e-03, 1.4231e-04, 0.0),
    9: (-36.847, -1.3503e-01, 1.2287e-01, -1.2435e-01, 1.0175e-01, -5.3522e-02, 1.5564e-02, -1.9136e-03),
    10: (-75.488, -8.7957e-02, 4.4815e-02, -2.7212e-02, 1.6285e-02, -5.5091e-03, 9.2318e-04, -6.2308e-05),
    11: (-2.3572, -2.3423e-02, -1.03e-02, 2.2145e-03, 5.8833e-04, -2.0043e-04, 1.9734e-05, -6.5887e-07),
    12: (-3.7051, 3.0629e-03, -1.7389e-02, 4.6903e-03, 7.8721e-05, -1.5372e-04, 1.7274e-05, -5.4822e-07),
    13: (-8.8531, -8.7054e-02, 2.1752e-02, -1.7465e-03, -3.5878e-05, 1.458e-05, -8.5546e-07, 1.6115e-08),
    14: (-11.072, -5.6755e-02, 1.8146e-02, -3.9012e-03, 5.128e-04, -4.0434e-05, 1.7616e-06, -3.2397e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9810880B2/embodiment-3")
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
