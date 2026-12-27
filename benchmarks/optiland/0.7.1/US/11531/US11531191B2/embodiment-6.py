"""US11531191B2/embodiment-6: miniature camera lens, 8 elements, 6.69 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.69 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.611, None),  # 1: stop
    (3.015, 0.817, (1.545, 56.1)),
    (8.245, 0.198, None),
    (10.189, 0.335, (1.587, 28.3)),
    (3.284, 0.051, None),  # 5
    (3.906, 0.787, (1.544, 56)),
    (55.114, 0.636, None),
    (86.834, 0.416, (1.686, 18.4)),
    (142.965, 0.385, None),
    (-4.724, 0.509, (1.582, 30.2)),  # 10
    (-9.362, 0.077, None),
    (2.944, 0.506, (1.544, 56)),
    (3.838, 0.7, None),
    (4.382, 0.585, (1.544, 56)),
    (-240.553, 0.54, None),  # 15
    (15.952, 0.617, (1.544, 56)),
    (2.34, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.278, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.58585, -2.0553e-03, -8.5374e-04, 9.4776e-05, -4.2864e-05, -1.2489e-05, 0.0, 0.0, 0.0, 0.0),
    3: (-5.6233, 2.5094e-03, -5.2151e-03, 3.2967e-03, -1.6685e-03, 3.701e-04, -2.5845e-05, 0.0, 0.0, 0.0),
    4: (-2.9899, -1.5469e-02, -1.1928e-03, 3.3948e-03, -2.1708e-03, 6.3468e-04, -6.706e-05, 1.1733e-06, 0.0, 0.0),
    5: (-8.6899, -2.8887e-04, -2.8505e-03, -8.0514e-04, 6.7523e-04, -2.3301e-04, 8.7809e-05, -1.2678e-05, 0.0, 0.0),
    6: (-5.3576, -3.3598e-03, 3.351e-03, -5.7909e-03, 3.1751e-03, -9.9382e-04, 1.9786e-04, -1.6856e-05, 0.0, 0.0),
    7: (-64.086, -2.9267e-03, -2.3078e-03, 3.4195e-03, -2.4531e-03, 9.8585e-04, -2.1598e-04, 1.9357e-05, 0.0, 0.0),
    8: (-29.072, -1.5959e-02, -7.5269e-03, 2.4598e-03, -1.6808e-03, 7.9122e-04, -1.9513e-04, 1.7301e-05, 0.0, 0.0),
    9: (-99.0, 7.423e-03, -2.3199e-02, 1.7281e-02, -9.6731e-03, 3.4676e-03, -7.3821e-04, 8.4142e-05, -3.8688e-06, 0.0),
    10: (-0.61818, 5.762e-02, -4.6361e-02, 2.6305e-02, -9.9381e-03, 2.4442e-03, -3.7113e-04, 3.1488e-05, -1.1445e-06, 0.0),
    11: (-1.6262, 1.8968e-02, -2.8864e-02, 1.4011e-02, -4.0193e-03, 7.4001e-04, -8.1704e-05, 4.8015e-06, -1.1418e-07, 0.0),
    12: (-9.1215, 3.5108e-03, 2.1121e-04, -4.2881e-04, -3.3237e-05, 2.8164e-05, -4.8409e-06, 3.9941e-07, -1.6061e-08, 2.4996e-10),
    13: (-4.5684, -2.7277e-02, 1.7333e-02, -5.8033e-03, 1.1006e-03, -1.3138e-04, 9.9786e-06, -4.6599e-07, 1.2225e-08, -1.389e-10),
    14: (-0.70677, 4.2068e-03, -7.2445e-03, 1.5452e-03, -2.9292e-04, 3.7951e-05, -2.8441e-06, 1.191e-07, -2.5965e-09, 2.295e-11),
    15: (-99.0, 3.6821e-02, -1.2677e-02, 2.1138e-03, -2.4925e-04, 2.2265e-05, -1.4136e-06, 5.776e-08, -1.3375e-09, 1.326e-11),
    16: (3.5597, -5.2411e-02, 1.0563e-02, -9.5496e-04, 2.8361e-05, 2.1017e-06, -2.4278e-07, 1.034e-08, -2.1475e-10, 1.8048e-12),
    17: (-5.389, -3.252e-02, 7.2672e-03, -1.0372e-03, 9.6306e-05, -5.917e-06, 2.3718e-07, -5.9294e-09, 8.359e-11, -5.0603e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11531191B2/embodiment-6")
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
