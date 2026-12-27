"""US9207435B2/embodiment-8: miniature camera lens, 5 elements, 3.7 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.7 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.391, 0.521, (1.544, 55.9)),  # 1
    (20.933, 0.032, None),
    (INF, 0.037, None),  # 3: stop
    (-16.187, 0.202, (1.639, 23.5)),
    (4.751, 0.431, None),  # 5
    (5.313, 0.267, (1.607, 26.6)),
    (7.547, 0.553, None),
    (-10.56, 0.4, (1.632, 23.4)),
    (15.261, 0.05, None),
    (1.611, 0.956, (1.544, 55.9)),  # 10
    (1.423, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.296, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.059134, -2.3601e-02, 1.0175e-01, -3.8078e-01, 5.22e-01, -3.4662e-01, -3.9034e-03, 0.0),
    2: (-1.0, -5.892e-02, -2.3133e-01, 1.1755e+00, -2.2818e+00, 1.93e+00, -6.5437e-01, 0.0),
    4: (-17.363, -5.5e-02, 1.016e-01, 7.1023e-01, -1.8645e+00, 1.8799e+00, -6.8877e-01, 0.0),
    5: (5.0, 5.4103e-03, 2.1092e-01, -2.8395e-02, 3.2726e-02, -4.3682e-01, 5.0594e-01, 0.0),
    6: (4.1156, -1.6703e-01, -2.2713e-01, -9.9135e-02, 3.1783e+00, -9.0221e+00, 1.0195e+01, -4.1666e+00),
    7: (2.8907, -1.4054e-01, -1.4953e-02, -8.4188e-01, 2.9826e+00, -4.5562e+00, 3.2984e+00, -9.0163e-01),
    8: (5.0, 3.917e-01, -7.5113e-01, 7.9092e-01, -5.9565e-01, 2.6294e-01, -6.2139e-02, 6.657e-03),
    9: (-1.0, 1.341e-01, -1.8473e-01, 1.1464e-01, -5.835e-02, 2.0971e-02, -4.1776e-03, 3.3625e-04),
    10: (-1.4582, -3.9409e-01, 2.5338e-01, -1.0107e-01, 2.6105e-02, -4.1735e-03, 3.7651e-04, -1.4766e-05),
    11: (-3.169, -1.7822e-01, 1.1037e-01, -5.4601e-02, 1.7621e-02, -3.366e-03, 3.4152e-04, -1.4059e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9207435B2/embodiment-8")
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
