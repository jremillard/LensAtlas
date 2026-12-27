"""US12775150B2/embodiment-11: wide-angle lens, 6 elements, 1.89 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.89 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.0286, 0.55, (1.544, 56)),  # 1
    (2.2085, 1.324, None),
    (-2.3815, 0.994, (1.544, 56)),
    (-1.1536, 0.04, None),
    (1.6524, 0.384, (1.615, 25.3)),  # 5
    (1.0357, 0.215, None),
    (INF, -0.086, None),  # 7: stop
    (1.7387, 0.737, (1.544, 56)),
    (-2.4937, 0.04, None),
    (4.75, 0.28, (1.669, 19.5)),  # 10
    (2.4834, 0.43, None),
    (INF, 0.34, None),
    (-10.7941, 0.513, (1.639, 23.5)),
    (6.2258, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.14, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (43.2927, -3.93039e-05, 1.40185e-03, -3.7544e-04, 4.74786e-05, -2.9785e-06, 8.1399e-08, 0.0, 0.0, 0.0),
    2: (0.150735, 4.40257e-03, -4.46528e-03, 1.56325e-02, -1.2365e-02, 5.37178e-03, -9.15935e-04, 0.0, 0.0, 0.0),
    3: (-1.51087, -6.63604e-02, 6.42828e-02, -3.07662e-02, 1.59222e-03, 4.69975e-03, -1.24593e-03, 0.0, 0.0, 0.0),
    4: (-6.41263, -4.14573e-02, 1.52268e-02, 1.53756e-02, -2.61154e-02, 1.67546e-02, -3.43227e-03, 0.0, 0.0, 0.0),
    5: (-5.54147, 1.27705e-01, 8.13279e-02, -7.01191e-01, 1.06312e+00, -1.07782e+00, 4.62896e-01, 0.0, 0.0, 0.0),
    6: (-0.539403, -6.61046e-01, 9.57336e-01, 7.73742e+00, -7.38896e+01, 2.91412e+02, -6.31399e+02, 7.26186e+02, -3.43926e+02, 0.0),
    8: (1.82457, -6.81587e-02, 2.58352e-01, 7.01512e-01, -5.60572e+00, 1.1907e+01, -8.81773e+00, 0.0, 0.0, 0.0),
    9: (1.38302, -1.04161e+00, 6.47471e+00, -2.38052e+01, 5.15088e+01, -6.00569e+01, 2.93672e+01, 0.0, 0.0, 0.0),
    10: (-89.5026, -1.17672e+00, 5.76144e+00, -2.10272e+01, 4.46364e+01, -5.23395e+01, 2.48872e+01, 8.6075e-01, 0.0, 0.0),
    11: (-19.8201, -1.73832e-01, 6.6247e-01, -1.3681e+00, 1.55066e+00, -4.53489e-01, -6.85229e-01, 4.86219e-01, 0.0, 0.0),
    13: (-20.3948, -2.59681e-01, 2.9648e-01, -6.50947e-01, 1.2443e+00, -1.57796e+00, 1.27436e+00, -6.15305e-01, 1.5964e-01, -1.6961e-02),
    14: (6.20773, -2.08843e-01, 1.48873e-01, -1.4069e-01, 1.07143e-01, -5.52968e-02, 1.71724e-02, -2.54657e-03, 2.54591e-05, 2.40019e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12775150B2/embodiment-11")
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
