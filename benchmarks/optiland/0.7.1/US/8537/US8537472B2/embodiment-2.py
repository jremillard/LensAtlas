"""US8537472B2/embodiment-2: miniature camera lens, 5 elements, 4.34 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.34 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.88469, 0.386, (1.544, 55.9)),  # 1
    (30.8642, 0.051, None),
    (INF, 0.891, None),  # 3: stop
    (-71.3099, 0.24, (1.64, 23.3)),
    (3.5569, 0.147, None),  # 5
    (2.30485, 0.775, (1.544, 55.9)),
    (5.1916, 0.249, None),
    (-4.3632, 1.01, (1.544, 55.9)),
    (-1.05586, 0.145, None),
    (-42.6931, 0.993, (1.535, 56.3)),  # 10
    (1.29925, 0.8, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.351, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (4.99063, -3.92208e-02, -2.08638e-02, -2.18111e-02, 3.30797e-03, -7.34974e-03, -4.92551e-03),
    2: (-1.0, -1.91687e-02, -2.60587e-02, 9.08512e-04, 1.12543e-02, -5.38484e-02, 3.45196e-02),
    4: (-20.0, -1.44597e-03, -5.28432e-02, -1.49646e-02, 4.00857e-02, -2.93967e-02, 7.30651e-03),
    5: (-7.05287, -3.45488e-03, -2.69588e-02, 1.26018e-02, -8.69883e-03, 2.83252e-03, -1.73844e-04),
    6: (-5.58943, -2.66618e-02, -3.74225e-03, 1.72662e-02, -1.32725e-02, 3.05728e-03, -1.11881e-04),
    7: (0.647525, -2.14588e-02, -2.37036e-02, 1.3068e-02, -3.23042e-03, 1.92915e-04, 0.0),
    8: (4.47636, 2.41519e-02, 1.23012e-02, -2.02889e-02, 1.48338e-02, -4.22994e-03, 4.50017e-04),
    9: (-2.90419, -5.75044e-02, 2.79589e-02, -1.0534e-02, 3.5956e-03, -3.68254e-04, 7.88854e-06),
    10: (-1.0, -1.08944e-02, -1.28752e-02, 4.21716e-03, -7.51399e-04, -1.5138e-04, 3.97237e-05),
    11: (-6.03741, -2.68188e-02, 5.90654e-03, -1.26548e-03, 1.27633e-04, -6.04979e-06, -3.79679e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8537472B2/embodiment-2")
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
