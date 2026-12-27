"""US10852514B2/embodiment-4: miniature camera lens, 5 elements, 3.67 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 380.0
STOP = 1
EPD = 3.67 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.336, None),  # 1: stop
    (1.332, 0.574, (1.545, 56.1)),
    (6.064, 0.105, None),
    (-17.651, 0.2, (1.669, 19.4)),
    (6.271, 0.144, None),  # 5
    (INF, 0.137, None),
    (38.079, 0.379, (1.566, 37.4)),
    (-34.649, 0.475, None),
    (380.223, 0.495, (1.544, 56)),
    (-2.528, 0.851, None),  # 10
    (-1.336, 0.34, (1.534, 55.9)),
    (-77.594, 0.1, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.232, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.60663, 3.2744e-02, 2.9569e-02, -1.2027e-03, -6.8675e-02, 1.5537e-01, -1.0643e-01, 0.0, 0.0, 0.0),
    3: (23.708, -1.0028e-01, 3.0427e-02, 3.1869e-01, -9.2225e-01, 1.1214e+00, -5.6219e-01, 0.0, 0.0, 0.0),
    4: (88.925, -1.0692e-01, 3.7313e-01, -7.5097e-03, -9.6977e-01, 1.5362e+00, -7.9149e-01, 0.0, 0.0, 0.0),
    5: (45.822, -5.9485e-02, 3.7299e-01, -5.2555e-02, -7.8252e-01, 1.2683e+00, -4.9151e-01, 0.0, 0.0, 0.0),
    7: (44.623, -2.6301e-01, 2.9954e-01, -9.6284e-01, 1.9192e+00, -2.371e+00, 1.322e+00, 0.0, 0.0, 0.0),
    8: (20.0, -2.3141e-01, 3.1134e-01, -1.0734e+00, 2.1973e+00, -2.6176e+00, 1.6375e+00, -3.886e-01, 0.0, 0.0),
    9: (-4.5, -1.1998e-01, 1.7088e-01, -5.7968e-01, 9.9579e-01, -1.0582e+00, 6.9889e-01, -2.7318e-01, 5.7839e-02, -5.1363e-03),
    10: (-19.924, -1.6293e-01, 1.876e-01, -2.3341e-01, 1.7738e-01, -6.2006e-02, 4.0366e-03, 3.4939e-03, -9.9146e-04, 8.3546e-05),
    11: (-1.0183, 3.9826e-02, -1.2292e-01, 1.4517e-01, -7.621e-02, 2.3012e-02, -4.2765e-03, 4.8359e-04, -3.0481e-05, 8.1733e-07),
    12: (-10.086, 3.6361e-02, -9.9241e-02, 7.6441e-02, -3.323e-02, 9.0145e-03, -1.5606e-03, 1.6751e-04, -1.0111e-05, 2.6072e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10852514B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
