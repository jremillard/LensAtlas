"""US10578838B2/embodiment-6: miniature camera lens, 5 elements, 5.14 mm, f/2.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.14 / 2.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.398, None),  # 1: stop
    (1.371, 0.604, (1.545, 56)),
    (16.603, 0.175, None),
    (-5.788, 0.24, (1.66, 20.4)),
    (4.46, 0.138, None),  # 5
    (INF, 0.081, None),
    (8.345, 0.464, (1.66, 20.4)),
    (-13.642, 0.281, None),
    (-2.433, 0.31, (1.614, 26)),
    (-2.646, 1.185, None),  # 10
    (-7.886, 0.429, (1.544, 56)),
    (3.732, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.574, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.20812, 1.2495e-02, 1.4591e-02, -1.9011e-02, 2.7664e-02, 0.0, 0.0, 0.0),
    3: (-98.386, -9.839e-03, -1.4241e-04, 9.8055e-02, -8.3643e-02, 0.0, 0.0, 0.0),
    4: (26.937, 1.5224e-02, 2.3389e-01, -1.9196e-01, 0.0, 0.0, 0.0, 0.0),
    5: (21.955, -5.6507e-02, 3.4543e-01, -2.2855e-01, 0.0, 0.0, 0.0, 0.0),
    7: (-3.04, -1.9569e-01, 1.4675e-01, -6.2571e-02, 0.0, 0.0, 0.0, 0.0),
    8: (12.284, -2.0164e-01, 1.4233e-02, -3.6194e-02, 0.0, 0.0, 0.0, 0.0),
    9: (0.17585, -1.2508e-01, 8.4626e-02, -1.2865e-01, 1.3941e-02, 0.0, 0.0, 0.0),
    10: (-21.162, -1.2702e-01, 2.556e-01, -1.8394e-01, 6.5049e-02, -9.5018e-03, 0.0, 0.0),
    11: (1.5219, -1.8255e-01, 1.2692e-01, -5.1987e-02, 1.3142e-02, -1.8468e-03, 1.2315e-04, -2.3788e-06),
    12: (-46.613, -1.1119e-01, 5.3147e-02, -1.8335e-02, 3.8481e-03, -4.5722e-04, 2.1118e-05, 4.4807e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10578838B2/embodiment-6")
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
