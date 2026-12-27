"""US10241305B2/embodiment-7: miniature camera lens, 6 elements, 3.7 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.7 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.364, None),  # 1: stop
    (1.616, 0.487, (1.545, 56.1)),
    (4.827, 0.304, None),
    (5.314, 0.253, (1.66, 20.4)),
    (2.411, 0.146, None),  # 5
    (4.897, 0.523, (1.534, 55.9)),
    (-6.265, 0.114, None),
    (96.887, 0.393, (1.66, 20.4)),
    (5.134, 0.252, None),
    (6.466, 0.526, (1.614, 26)),  # 10
    (-1.592, 0.271, None),
    (-5.609, 0.32, (1.582, 30.2)),
    (1.297, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.35, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.36586, 1.0506e-02, 2.2224e-02, -2.3064e-02, 4.7275e-02, -3.5508e-02, 1.4566e-02, 0.0),
    3: (-23.565, -7.7813e-03, -2.4437e-02, 1.5366e-01, -2.6237e-01, 2.2042e-01, -7.7465e-02, 0.0),
    4: (-90.0, -2.0407e-01, 7.0763e-02, 1.2181e-01, -2.5017e-01, 1.9378e-01, -7.2803e-02, 0.0),
    5: (-13.515, -1.8134e-01, 1.2453e-01, -1.3328e-01, 2.5494e-01, -2.8084e-01, 1.1369e-01, 0.0),
    6: (5.7035, -6.3066e-02, 3.5897e-02, -2.9469e-01, 5.394e-01, -4.9292e-01, 1.6951e-01, 0.0),
    7: (-69.091, -1.8824e-01, 2.8631e-01, -3.4841e-01, 1.9079e-01, -6.6305e-02, 1.3766e-02, 0.0),
    8: (-90.0, -3.8113e-01, 5.5418e-01, -7.2826e-01, 8.3343e-01, -7.9509e-01, 4.7171e-01, -1.1782e-01),
    9: (-14.314, -3.0915e-01, 2.1002e-01, -1.2865e-01, 8.0242e-02, -5.7048e-02, 3.0971e-02, -6.3166e-03),
    10: (-46.405, 4.217e-02, -1.7135e-01, 4.5425e-02, 4.9972e-02, -5.8961e-02, 2.1951e-02, -2.4439e-03),
    11: (-8.5731, 1.1164e-01, -1.5067e-01, 5.3584e-04, 7.3895e-02, -4.0189e-02, 8.6074e-03, -6.8032e-04),
    12: (3.7892, -1.5156e-01, -1.3037e-01, 1.9731e-01, -8.7012e-02, 1.8362e-02, -1.8883e-03, 7.4745e-05),
    13: (-7.747, -1.7281e-01, 9.4225e-02, -3.2888e-02, 7.2451e-03, -1.0318e-03, 8.3524e-05, -2.6156e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241305B2/embodiment-7")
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
