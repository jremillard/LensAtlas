"""US8508863B2/embodiment-1: miniature camera lens, 4 elements, 2.1 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.1 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.09004, 0.429, (1.544, 55.9)),  # 1
    (-4.2193, -0.052, None),
    (INF, 0.404, None),  # 3: stop
    (-3.9103, 0.235, (1.64, 23.3)),
    (3.9883, 0.122, None),  # 5
    (-1.85391, 0.576, (1.544, 55.9)),
    (-0.59166, 0.03, None),
    (0.86325, 0.3, (1.53, 55.8)),
    (0.47055, 0.6, None),
    (INF, 0.21, (1.516, 64.1)),  # 10
    (INF, 0.412, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.59683, -1.01741e-01, -3.92792e-01, 4.45851e-01, -1.79802e+00, 0.0, 0.0, 0.0),
    2: (-60.6689, -4.4668e-01, 1.05167e-01, -1.15326e+00, 1.86827e+00, 0.0, 0.0, 0.0),
    4: (0.999768, -9.06257e-01, 1.88816e-01, 4.87421e-01, -2.36613e-01, 3.47449e+00, 0.0, 0.0),
    5: (-90.0, -3.01885e-01, -1.13202e-01, 1.76693e-01, 0.0, 0.0, 0.0, 0.0),
    6: (4.12616, 7.81286e-01, -3.84511e+00, 1.87228e+01, -6.38364e+01, 1.34041e+02, -1.4872e+02, 6.77491e+01),
    7: (-3.99144, -8.42936e-01, 1.72697e+00, -2.13582e+00, -4.15782e-01, 4.66286e+00, -2.78042e+00, -3.45853e-01),
    8: (-5.95483, -1.56548e-01, 1.26107e-01, -1.29509e-01, 1.36244e-01, -8.41948e-02, 2.49831e-02, -2.71692e-03),
    9: (-3.83631, -2.05742e-01, 1.87654e-01, -1.49695e-01, 7.64449e-02, -1.92609e-02, 3.4736e-04, 4.89946e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8508863B2/embodiment-1")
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
