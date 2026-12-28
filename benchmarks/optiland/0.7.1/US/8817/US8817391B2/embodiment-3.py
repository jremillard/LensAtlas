"""US8817391B2/embodiment-3: miniature camera lens, 4 elements, 3.03 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.03 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.121, None),  # 1: stop
    (1.374, 0.405, (1.544, 55.9)),
    (82.293, 0.109, None),
    (9.054, 0.275, (1.633, 23.4)),
    (1.948, 0.32, None),  # 5
    (-18.275, 1.018, (1.535, 55.7)),
    (-0.74, 0.112, None),
    (-10.272, 0.3, (1.535, 55.7)),
    (0.889, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.561, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (0.18173, -5.8036e-03, 1.901e-02, 2.1847e-02, 3.008e-02, -1.022e-01, 4.2552e-02, -6.1981e-02, 5.0844e-02, 6.4363e-01, 6.0112e-02, 6.0392e-01, 1.087e-01, -2.8605e+00),
    3: (100.0, 2.5381e-02, 3.7905e-02, 2.6858e-02, 3.5112e-02, -2.3503e-01, 4.978e-02, 8.2075e-01, 8.4017e-02, -4.4193e-01, 1.3544e-01, -1.1346e-01, 1.6629e-01, -1.2852e+00),
    4: (-23.391, -2.5509e-02, 0.0, -2.3157e-02, 0.0, 4.9293e-02, 0.0, 5.0942e-02, 0.0, 2.4687e-01, 0.0, -8.807e-02, 0.0, -5.84e-01),
    5: (1.5483, 8.4516e-03, 0.0, -4.1096e-03, 0.0, -2.1311e-02, 0.0, 9.7674e-02, 0.0, 7.948e-03, 0.0, -6.4252e-03, 0.0, -7.6596e-02),
    6: (100.0, 1.6012e-03, 0.0, 2.5125e-02, 0.0, 5.7102e-02, 0.0, -1.5662e-01, 0.0, 2.6052e-01, 0.0, -1.51e-01, 0.0, 2.1984e-02),
    7: (-4.1135, -1.9311e-01, 0.0, 1.3261e-01, 0.0, -9.2975e-02, 0.0, 4.9956e-02, 0.0, 1.9202e-02, 0.0, -1.3641e-02, 0.0, 3.3764e-03),
    8: (-1.0, -1.9397e-01, 0.0, -2.9642e-02, 0.0, 1.1613e-01, 0.0, -9.6448e-02, 0.0, 4.7145e-02, 0.0, -9.8911e-03, 0.0, 3.4815e-04),
    9: (-7.8911, -1.692e-01, 0.0, 9.5521e-02, 0.0, -4.5552e-02, 0.0, 1.4459e-02, 0.0, -3.4865e-03, 0.0, 6.9322e-04, 0.0, -8.2036e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8817391B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
