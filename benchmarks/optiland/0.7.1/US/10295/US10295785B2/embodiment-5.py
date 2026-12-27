"""US10295785B2/embodiment-5: miniature camera lens, 7 elements, 8.007 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.007 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.58335, None),  # 1: stop
    (6.64662, 0.397928, (1.565, 58)),
    (5.25623, 0.283744, None),
    (3.71325, 0.742511, (1.565, 58)),
    (6.74513, 1.074147, None),  # 5
    (5.48461, 0.2918, (1.661, 20.4)),
    (4.31612, 0.47071, None),
    (-238.046, 2.505431, (1.565, 58)),
    (-3.86946, 0.625032, None),
    (-8.93864, 0.725621, (1.544, 55.9)),  # 10
    (11.92597, 0.904884, None),
    (10.04936, 1.883706, (1.583, 30.2)),
    (-2.2618, 0.05, None),
    (13.27387, 0.994877, (1.661, 20.4)),
    (1.68238, 1.5, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.81835, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -3.74631e-03, 7.02748e-04, -6.43396e-05, 2.48174e-06),
    3: (0.0, -1.45902e-02, 1.86591e-03, -1.67177e-04, 6.44064e-06),
    4: (0.0, -1.01631e-02, 3.97548e-04, -8.47892e-05, 2.77471e-06),
    5: (0.0, 3.66341e-04, -7.22942e-04, 7.2316e-06, -3.93349e-07),
    6: (0.0, -1.83195e-02, 3.83296e-04, -4.20008e-05, 1.0906e-06),
    7: (0.0, -1.75693e-02, 6.98827e-04, -2.88985e-05, 3.73437e-08),
    8: (50.0, -2.04184e-03, 1.71598e-04, -3.00524e-05, 5.17134e-07),
    9: (-3.743928, -5.11732e-03, 1.38903e-04, -6.7702e-06, 1.88537e-07),
    10: (1.401527, -2.4736e-03, 3.67677e-04, -1.21472e-05, 1.5133e-07),
    11: (-50.0, -6.90957e-03, 2.12756e-04, -2.71239e-06, 1.20898e-08),
    12: (-10.534321, 8.77768e-04, -1.23371e-04, 3.43978e-06, -1.43643e-07),
    13: (-7.862478, 2.88402e-03, -7.06382e-05, -1.90258e-06, 3.80495e-08),
    14: (-29.148772, -4.86974e-03, 2.04653e-05, 5.76532e-06, -1.26461e-07),
    15: (-5.102393, -2.53131e-03, 7.72532e-05, -1.42055e-06, 8.91223e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10295785B2/embodiment-5")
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
