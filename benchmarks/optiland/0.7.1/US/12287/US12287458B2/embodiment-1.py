"""US12287458B2/embodiment-1: telephoto lens, 5 elements, 26.12 mm, f/3.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 26.12 / 3.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.717, None),  # 1: stop
    (10.512, 2.77, (1.544, 56)),
    (-31.143, 1.434, None),
    (12.847, 1.201, (1.679, 18.4)),
    (4.931, 0.639, None),  # 5
    (33.299, 1.6, (1.544, 56)),
    (15.579, 0.104, None),
    (24.092, 1.403, (1.66, 20.4)),
    (-29.114, 0.08, None),
    (4.111, 1.093, (1.544, 56)),  # 10
    (3.864, 12.0, None),
    (INF, 0.452, (1.517, 64.2)),
    (INF, 3.356, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.73044, -9.4144e-05, -1.9565e-05, 2.8684e-06, -2.2662e-07, 8.6112e-09, -1.2768e-10, 0.0),
    3: (14.137, 7.5771e-05, 4.2602e-05, -4.8406e-07, -2.7614e-07, 1.9767e-08, -4.2288e-10, 0.0),
    4: (-1.9528, -4.1687e-03, 7.0561e-04, -7.5306e-05, 4.7163e-06, -1.5673e-07, 2.0884e-09, 0.0),
    5: (0.29944, -7.8053e-03, 1.4521e-03, -2.0161e-04, 1.5219e-05, -5.8729e-07, 8.1326e-09, 0.0),
    6: (27.537, 6.676e-04, 6.726e-04, -1.0739e-04, 8.346e-06, -2.4717e-07, -1.9428e-09, 1.6827e-10),
    7: (-64.51, 2.2745e-03, 1.2573e-05, -2.3728e-05, 4.1722e-06, -3.6071e-07, 1.9111e-08, -4.6116e-10),
    8: (33.648, 3.4078e-03, -5.1455e-04, 7.467e-05, -7.5137e-06, 4.5456e-07, -1.2072e-08, 4.7605e-11),
    9: (-5.5038, 2.2606e-03, -5.9327e-04, 1.144e-04, -1.4453e-05, 1.1178e-06, -4.6022e-08, 7.9795e-10),
    10: (-2.8623, -4.6195e-03, -4.5716e-04, 9.144e-05, -1.216e-05, 1.0459e-06, -4.765e-08, 8.1422e-10),
    11: (-2.5067, -4.4431e-03, -4.2983e-05, 7.1127e-06, 8.6461e-07, -1.0175e-07, 3.0479e-09, -1.7423e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12287458B2/embodiment-1")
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
