"""US11092785B2/embodiment-4: miniature camera lens, 5 elements, 3.62 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 3.62 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.307, None),  # 1: stop
    (1.308, 0.588, (1.545, 56.1)),
    (5.506, 0.086, None),
    (36.347, 0.21, (1.669, 19.4)),
    (4.901, 0.18, None),  # 5
    (INF, 0.157, None),
    (-14.842, 0.366, (1.566, 37.4)),
    (-11.142, 0.473, None),
    (4.24, 0.384, (1.566, 37.4)),
    (11.055, 0.274, None),  # 10
    (2.754, 0.599, (1.534, 55.9)),
    (1.295, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.364, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.042309, -2.7285e-02, 2.1071e-01, -9.6562e-01, 2.3945e+00, -3.5301e+00, 2.7812e+00, -9.7079e-01, 0.0, 0.0),
    3: (16.854, -1.4551e-01, -1.3029e-01, 1.0493e+00, -2.8265e+00, 3.9711e+00, -3.1092e+00, 1.0212e+00, 0.0, 0.0),
    4: (-99.0, -1.4165e-01, 1.6328e-01, 1.2171e+00, -4.2543e+00, 6.9112e+00, -5.9155e+00, 2.1418e+00, 0.0, 0.0),
    5: (-12.888, -6.5656e-03, 2.6528e-01, 4.5272e-01, -1.1599e+00, 5.3901e-01, 1.1795e+00, -9.2383e-01, 0.0, 0.0),
    7: (-30.875, -2.5252e-01, 1.0756e-01, -5.9641e-01, 2.6774e+00, -6.9379e+00, 9.1711e+00, -5.1346e+00, 6.2447e-01, 0.0),
    8: (32.766, -2.1667e-01, 5.4045e-03, -7.1953e-02, 4.3069e-01, -8.2088e-01, 7.2058e-01, -2.2121e-01, 0.0, 0.0),
    9: (0.86977, 5.8512e-02, -3.8471e-01, 6.7087e-01, -8.9777e-01, 7.6396e-01, -4.3223e-01, 1.6023e-01, -3.4135e-02, 3.0804e-03),
    10: (-52.379, 8.1312e-03, -1.565e-01, 2.6519e-01, -3.0267e-01, 1.9232e-01, -6.7631e-02, 1.312e-02, -1.3026e-03, 5.0754e-05),
    11: (-2.4179, -4.3977e-01, 1.8434e-01, -1.1152e-03, -2.146e-02, 7.7565e-03, -1.3702e-03, 1.3515e-04, -7.0872e-06, 1.5263e-07),
    12: (-1.0629, -4.1219e-01, 2.9988e-01, -1.7888e-01, 7.6613e-02, -2.1834e-02, 3.9563e-03, -4.3399e-04, 2.6196e-05, -6.6735e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11092785B2/embodiment-4")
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
