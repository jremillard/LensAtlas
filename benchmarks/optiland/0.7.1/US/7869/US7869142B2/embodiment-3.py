"""US7869142B2/embodiment-3: miniature camera lens, 4 elements, 4.24 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.24 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.14, None),  # 1: stop
    (1.51834, 0.599, (1.544, 55.9)),
    (-23.7377, 0.05, None),
    (9.6736, 0.32, (1.632, 23.4)),
    (2.36057, 0.745, None),  # 5
    (-0.84316, 0.364, (1.544, 55.9)),
    (-0.98064, 0.05, None),
    (2.01556, 0.691, (1.53, 55.8)),
    (1.96939, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.335, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.947626, 7.29182e-03, -8.03325e-03, -4.11333e-02, -2.20049e-01, 3.60374e-01, -5.25833e-02, -3.80868e-01),
    3: (-436.046, -1.27714e-01, -7.93891e-03, -6.88375e-02, -3.98449e-02, 8.91153e-02, 5.88562e-02, -2.29593e-01),
    4: (-363.39, 3.89137e-03, -1.58039e-02, 1.51037e-02, -1.08148e-01, 3.11765e-01, -6.51139e-02, -1.94268e-01),
    5: (-4.55198, 1.26188e-01, 3.4847e-02, 6.36796e-02, -1.6032e-01, 8.97582e-02, 3.43467e-01, -3.25355e-01),
    6: (-4.30965, -3.64845e-01, 3.1463e-01, 1.15843e-02, -8.04019e-02, -3.25299e-01, 7.30142e-01, -5.88094e-01),
    7: (-1.5034, -3.60781e-02, -3.07211e-03, 8.18925e-02, 5.6456e-02, -4.96281e-02, -4.72385e-02, 2.73407e-02),
    8: (-18.8859, -7.21243e-02, 3.79901e-02, -1.06076e-02, 1.2221e-03, 1.20602e-04, -7.0095e-05, 8.21767e-06),
    9: (-13.358, -6.78385e-02, 1.96378e-02, -5.07918e-03, 6.82124e-04, -2.86066e-06, -1.2881e-05, 7.72468e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7869142B2/embodiment-3")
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
