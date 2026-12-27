"""US10215955B2/embodiment-4: miniature camera lens, 5 elements, 4.17 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.17 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.477, 0.51, (1.544, 55.9)),  # 1
    (8.442, 0.242, None),
    (INF, 0.143, None),  # 3: stop
    (-6.647, 0.77, (1.804, 46.5)),
    (-3.755, 0.04, None),  # 5
    (-49.674, 0.97, (1.66, 20.4)),
    (8.242, 0.346, None),
    (-3.31, 1.356, (1.544, 55.9)),
    (-1.621, 0.222, None),
    (3.265, 1.12, (1.639, 23.5)),  # 10
    (1.456, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.264, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.2828, -8.8823e-03, -6.6797e-03, -7.1591e-04, -7.7695e-04, -2.5217e-03, 0.0, 0.0),
    2: (-4.9816, -4.8034e-03, -1.0018e-02, 2.3183e-04, -9.9628e-03, 3.4452e-03, 0.0, 0.0),
    6: (-12.795, -4.697e-02, -8.5488e-03, 4.309e-04, -7.0653e-03, 5.5299e-04, 0.0, 0.0),
    7: (6.3345, -1.8392e-02, -2.0364e-03, 1.8137e-03, -1.1053e-03, 1.6543e-04, 0.0, 0.0),
    8: (-9.1283, -1.5353e-02, -1.1712e-02, 1.7702e-02, -7.1379e-03, 1.5363e-03, -1.417e-04, 0.0),
    9: (-1.0546, -8.7797e-02, 1.0883e-01, -9.4654e-02, 5.2531e-02, -1.7763e-02, 3.3105e-03, -2.5191e-04),
    10: (-38.464, -4.6276e-02, 1.3764e-03, 7.5885e-03, -3.8364e-03, 8.6654e-04, -9.6724e-05, 4.3211e-06),
    11: (-4.0852, -4.5743e-02, 1.3824e-02, -2.6807e-03, 3.1742e-04, -2.2735e-05, 9.0067e-07, -1.512e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10215955B2/embodiment-4")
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
