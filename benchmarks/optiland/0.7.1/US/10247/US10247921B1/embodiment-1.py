"""US10247921B1/embodiment-1: miniature camera lens, 7 elements, 3.803 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.803 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (1.7834, 0.206, (1.7225, 29.23)),
    (1.4224, 0.05, None),
    (1.8648, 0.481, (1.5445, 55.99)),
    (-9.8995, 0.03, None),  # 5
    (8.5824, 0.209, (1.6713, 19.24)),
    (5.5144, 0.512, None),
    (17.0339, 0.471, (1.6713, 19.24)),
    (5.3492, 0.329, None),
    (-5.2036, 0.924, (1.5449, 55.93)),  # 10
    (-0.9805, 0.03, None),
    (11.8043, 0.396, (1.5449, 55.93)),
    (5.9507, 0.196, None),
    (5.78, 0.2, (1.5352, 56.09)),
    (0.9951, 0.499, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.5488, -4.3572e-02, -6.7356e-03, -9.6729e-03, -1.2395e-01, 2.402e-01, -2.1223e-01, 7.1833e-02),
    3: (-2.5449, -3.4451e-02, 2.4645e-02, -2.3703e-01, 3.317e-01, -3.9142e-01, 2.1587e-01, -2.3064e-02),
    4: (-7.3332, 1.1354e-01, -5.334e-02, -9.4853e-02, 2.2227e-01, -1.0923e-01, -1.0712e-01, 9.4141e-02),
    5: (63.604, 3.31e-02, -1.8854e-01, 3.4381e-01, -2.0316e-01, 2.4283e-01, -2.8144e-01, 4.8864e-02),
    6: (0.0, -1.2122e-02, -1.7827e-01, 3.3916e-01, -4.6935e-01, 5.3057e-01, -4.1714e-01, 5.0286e-02),
    7: (0.0, -7.886e-02, 5.136e-02, -1.8682e-01, 2.0014e-01, 4.6163e-03, -2.4512e-01, 1.3222e-01),
    8: (75.118, -1.4503e-01, 9.038e-03, -1.6884e-02, 6.3514e-03, 1.4365e-02, -2.0706e-02, 4.1215e-03),
    9: (5.7236, -1.0404e-01, 1.3019e-02, -8.8663e-04, -2.9018e-04, 3.4357e-03, -1.0963e-06, -3.8208e-04),
    10: (9.1136, -1.0901e-02, -2.9568e-05, -9.7989e-03, 1.5165e-03, 1.7123e-03, 1.6044e-04, -5.8208e-05),
    11: (-3.2269, -5.9035e-02, 1.706e-02, -3.3013e-03, -7.7068e-05, -7.5057e-05, -6.0924e-06, 1.5681e-05),
    12: (-110.89, -1.4504e-02, 5.019e-03, -1.0612e-03, -3.4856e-04, 4.0426e-05, 7.716e-06, -6.3362e-07),
    13: (-83.76, -1.2241e-03, -4.8649e-03, -1.8686e-04, 2.2947e-05, 7.6133e-07, -9.703e-08, 1.4928e-07),
    14: (-3.192, -5.4868e-02, 7.1072e-04, 7.8154e-04, 2.3902e-05, -4.3442e-06, -8.9863e-07, -6.971e-08),
    15: (-4.6818, -4.3056e-02, 7.0576e-03, -4.6868e-04, -1.4133e-05, 1.9855e-06, 1.598e-07, -2.2188e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10247921B1/embodiment-1")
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
