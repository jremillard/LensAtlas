"""US10209488B2/embodiment-9: wide-angle lens, 5 elements, 2.07 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.07 / 2.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.635, 0.252, (1.545, 56)),  # 1
    (-2.546, 0.778, None),
    (INF, 0.038, None),  # 3: stop
    (18.489, 0.698, (1.544, 56)),
    (-1.156, 0.025, None),  # 5
    (2.392, 0.2, (1.66, 20.4)),
    (1.345, 0.445, None),
    (-2.64, 0.798, (1.544, 56)),
    (-0.88, 0.161, None),
    (2.66, 0.58, (1.614, 26)),  # 10
    (0.75, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.032, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.19903, 2.0082e-01, -1.4005e-01, 1.0764e-01, -5.2248e-02, 1.4402e-02, -1.6227e-03, 0.0),
    2: (1.8187, 2.5887e-01, -2.125e-01, 2.293e-01, -1.5118e-01, 5.7291e-02, -8.3767e-03, 0.0),
    4: (-36.893, -1.1692e-01, -2.6908e-01, 1.2476e+00, -7.4049e+00, 1.2327e+01, 0.0, 0.0),
    5: (-0.67884, -1.5269e-02, -3.5555e-01, 1.6149e+00, -3.6707e+00, 2.451e+00, 0.0, 0.0),
    6: (2.0211, -3.9999e-01, 4.1917e-01, -2.0204e-03, -8.1785e-01, 9.1476e-01, -3.0511e-01, 0.0),
    7: (-1.3735, -3.7966e-01, 5.1898e-01, -4.3704e-01, 1.5925e-01, 1.2679e-02, -1.5977e-02, 0.0),
    8: (-2.5535, 1.0684e-01, -3.3633e-01, 7.5102e-01, -7.7659e-01, 4.3851e-01, -1.3296e-01, 1.6935e-02),
    9: (-1.2908, 1.6487e-03, 1.3871e-01, -4.3119e-01, 5.9103e-01, -3.4624e-01, 9.192e-02, -9.1819e-03),
    10: (-90.0, -2.1323e-01, 4.7964e-02, 6.4762e-02, -6.5007e-02, 2.6614e-02, -5.1711e-03, 3.88e-04),
    11: (-5.1562, -1.1033e-01, 6.2955e-02, -2.3226e-02, 5.369e-03, -7.6353e-04, 6.1e-05, -2.1025e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10209488B2/embodiment-9")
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
