"""US8576503B2/embodiment-6: miniature camera lens, 4 elements, 3.25 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.25 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.139, None),  # 1: stop
    (1.27163, 0.554, (1.535, 56.3)),
    (20.0, 0.137, None),
    (-16.4828, 0.386, (1.634, 23.8)),
    (3.7332, 0.492, None),  # 5
    (-1.20576, 0.45, (1.543, 56.5)),
    (-3.2018, 0.05, None),
    (0.90285, 0.966, (1.53, 55.8)),
    (1.39905, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.352, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.642522, 3.93817e-02, 1.47946e-01, -1.60916e-01, -2.19531e-01, 2.39237e-08, 0.0),
    3: (50.0, 3.81559e-02, -6.85904e-01, 1.31517e+00, -2.51584e+00, -1.33191e-07, 0.0),
    4: (-1.0, -1.75537e-02, -9.55982e-01, 1.74609e+00, -3.05078e+00, 5.96448e-08, 0.0),
    5: (10.0965, 9.9888e-02, -5.90993e-01, 1.03308e+00, -1.21029e+00, 6.8855e-01, 0.0),
    6: (-16.1448, -1.0097e-01, -2.4496e-01, 2.43533e-01, 4.69268e-02, -3.66392e-01, 0.0),
    7: (6.50165, -4.35899e-01, 5.05802e-01, -3.02678e-01, 7.74137e-02, 2.98614e-02, -5.58902e-05),
    8: (-6.50611, -2.21652e-01, 1.36078e-01, -3.66538e-02, 3.96467e-03, 1.72251e-04, 4.77098e-06),
    9: (-2.07285, -1.86338e-01, 8.34935e-02, -2.73468e-02, 5.26591e-03, -4.33521e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576503B2/embodiment-6")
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
