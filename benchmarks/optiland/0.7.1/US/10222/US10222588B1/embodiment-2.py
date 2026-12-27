"""US10222588B1/embodiment-2: miniature camera lens, 7 elements, 4.007 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.007 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (16.85, 0.18, (1.8052, 25.46)),
    (5.783, 0.102, None),
    (3.171, 0.494, (1.5445, 55.99)),
    (-12.685, 0.03, None),  # 5
    (2.939, 0.173, (1.6713, 19.24)),
    (3.003, 0.497, None),
    (9.823, 0.414, (1.6713, 19.24)),
    (4.649, 0.254, None),
    (-15.267, 1.049, (1.5352, 56.12)),  # 10
    (-1.157, 0.02, None),
    (15.726, 0.623, (1.73, 54)),
    (3.167, 0.1, None),
    (3.607, 0.75, (1.5352, 56.12)),
    (1.497, 1.154, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.227, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (68.393, -2.4268e-02, -1.031e-02, 7.1169e-03, 4.1725e-03, -4.9214e-03, 1.4276e-03, 0.0),
    3: (-6.3418, -2.1268e-02, -6.5362e-03, 8.9942e-03, 5.4525e-03, -7.1052e-03, 3.6149e-03, 0.0),
    4: (-5.954, -1.5159e-02, -1.9833e-02, -2.2177e-02, -8.9347e-04, 1.0077e-02, -1.5401e-02, 0.0),
    5: (123.84, -7.3044e-02, -1.0904e-02, -9.9963e-03, -1.1112e-03, -6.443e-05, -4.3913e-03, 1.3034e-03),
    6: (0.0, -9.162e-03, 4.831e-03, 4.2753e-03, -6.114e-03, -7.6058e-04, 1.9445e-04, -2.2016e-04),
    7: (0.0, 2.0288e-03, 1.3824e-02, 1.1295e-03, -8.9287e-04, -2.3919e-03, 9.0418e-04, -4.4742e-04),
    8: (-9.1177, -1.1228e-01, -1.3142e-02, -9.5665e-03, 1.0653e-02, 8.3257e-03, 1.5947e-03, -2.1989e-03),
    9: (8.6599, -7.1902e-02, -7.1531e-03, 2.2614e-04, -1.0613e-03, 5.4432e-06, 0.0, 0.0),
    10: (36.196, -1.7423e-03, 1.6183e-02, -9.2076e-03, -5.1387e-04, 4.4267e-04, 0.0, 0.0),
    11: (-2.7398, -7.2467e-02, 1.7845e-02, -2.2081e-03, 7.4732e-04, 0.0, 0.0, 0.0),
    12: (31.785, -1.7084e-02, 1.7343e-03, 4.29e-05, -5.2798e-05, 0.0, 0.0, 0.0),
    13: (-2.389, -3.0668e-03, -1.6859e-04, -1.3244e-05, 5.1021e-06, 0.0, 0.0, 0.0),
    14: (-2.0842, -1.4746e-03, -2.2954e-04, 5.1723e-06, 3.7132e-06, 0.0, 0.0, 0.0),
    15: (-5.7192, -1.0054e-02, 2.0924e-03, -2.1224e-04, 6.4832e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10222588B1/embodiment-2")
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
