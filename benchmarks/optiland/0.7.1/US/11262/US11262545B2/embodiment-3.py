"""US11262545B2/embodiment-3: telephoto lens, 6 elements, 13.82 mm, f/3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 13.82 / 3.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.69, None),  # 1
    (4.002, 2.1, (1.544, 56)),
    (-109.611, 0.11, None),
    (8.373, 0.35, (1.566, 37.4)),
    (3.021, 0.127, None),  # 5
    (6.112, 0.672, (1.544, 56)),
    (-5.804, -0.077, None),
    (INF, 0.163, None),  # 8: stop
    (-7.861, 1.668, (1.559, 40.4)),
    (6.425, 0.376, None),  # 10
    (-3.546, 0.788, (1.705, 14)),
    (-3.917, 0.222, None),
    (96.866, 0.3, (1.614, 26)),
    (25.244, 0.64, None),
    (INF, 5.0, (1.517, 64.2)),  # 15
    (INF, 2.618, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.2195, 3.0067e-04, -1.8367e-04, 4.9942e-05, -7.542e-06, 4.8448e-07, 0.0, 0.0),
    3: (-90.0, 1.5786e-02, -3.1323e-03, 1.3846e-03, -4.179e-04, 7.1498e-05, 0.0, 0.0),
    4: (14.35, -4.0092e-02, 1.8872e-02, -7.7143e-03, 1.7157e-03, -1.6139e-04, 0.0, 0.0),
    5: (1.1426, -5.9417e-02, 3.1201e-02, -1.2559e-02, 3.4903e-03, -4.0377e-04, 0.0, 0.0),
    6: (0.0, 5.3768e-03, 8.6495e-04, 2.8222e-04, 2.3125e-04, -4.9632e-05, 0.0, 0.0),
    7: (0.0, -6.3668e-05, 1.17e-03, 6.4537e-04, -3.463e-04, 4.6847e-05, 0.0, 0.0),
    9: (-1.0, -1.1009e-02, 8.4339e-03, -1.2494e-03, -1.0636e-05, 4.4472e-05, 0.0, 0.0),
    10: (3.7094, -9.5023e-03, -1.5085e-02, 1.0602e-02, -3.2062e-03, 5.724e-05, 0.0, 0.0),
    11: (3.9357, 5.1955e-02, -4.647e-02, 4.2722e-02, -1.6193e-02, 2.2522e-03, 8.6783e-05, 0.0),
    12: (-1.0, 3.5574e-02, -6.7942e-02, 6.1284e-02, -2.717e-02, 5.6042e-03, -4.3142e-04, 0.0),
    13: (-90.0, -3.8688e-02, -7.7062e-02, 6.8119e-02, -2.7488e-02, 4.6923e-03, -7.311e-04, 1.7521e-04),
    14: (-90.0, -4.539e-02, -1.931e-02, 1.845e-02, -3.7775e-03, -2.0274e-03, 1.0766e-03, -1.3619e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11262545B2/embodiment-3")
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
