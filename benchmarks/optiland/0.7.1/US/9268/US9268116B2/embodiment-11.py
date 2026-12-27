"""US9268116B2/embodiment-11: miniature camera lens, 6 elements, 3.63 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.63 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.211, None),  # 1: stop
    (1.535, 0.509, (1.544, 55.9)),
    (-18.728, 0.07, None),
    (-4.747, 0.24, (1.64, 23.3)),
    (40.277, 0.401, None),  # 5
    (13.653, 0.24, (1.64, 23.3)),
    (5.727, 0.107, None),
    (-4.49, 0.395, (1.544, 55.9)),
    (-7.238, 0.051, None),
    (166.683, 0.774, (1.544, 55.9)),  # 10
    (-1.041, 0.315, None),
    (-3.779, 0.398, (1.535, 55.7)),
    (1.199, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.379, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.0836, 1.3264e-01, -8.2477e-02, 2.1026e-01, -6.8917e-01, 9.2126e-01, -5.1198e-01),
    3: (-1.0, -6.671e-02, 1.1914e-01, -8.4909e-02, -3.7192e-01, 6.5441e-01, -2.9644e-01),
    4: (-12.18, -2.9006e-02, 1.7014e-01, 2.0773e-01, -1.318e+00, 1.8725e+00, -7.8971e-01),
    5: (-1.0, -2.4325e-02, 1.4864e-01, -1.6329e-01, -8.8726e-02, 1.7547e-01, -7.4911e-02),
    6: (-20.0, -4.1986e-01, 4.7442e-02, -3.9588e-01, 6.8222e-01, -3.7305e-01, -7.7146e-05),
    7: (-20.0, -2.7447e-01, -2.9121e-02, 7.9085e-02, 7.8569e-02, -2.4674e-02, -4.1779e-03),
    8: (1.8661, 1.1675e-02, 1.6428e-02, 1.1069e-02, -3.0061e-03, 3.0621e-03, -1.1898e-03),
    9: (-20.0, -3.2791e-02, -3.1137e-02, -6.4796e-03, 3.8485e-03, 4.5398e-03, 9.1337e-04),
    10: (0.0, 6.1515e-02, -2.6721e-03, -1.2863e-01, 1.3431e-01, -6.4235e-02, 1.1946e-02),
    11: (-4.7672, -2.6425e-02, 1.6094e-01, -1.1059e-01, 3.2643e-02, -4.5294e-03, 2.3416e-04),
    12: (-24.415, -4.4936e-02, -2.6758e-02, 2.5507e-02, -7.4051e-03, 9.5983e-04, -4.4722e-05),
    13: (-8.1375, -6.3158e-02, 2.1776e-02, -6.7714e-03, 1.3129e-03, -1.6626e-04, 1.0172e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9268116B2/embodiment-11")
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
