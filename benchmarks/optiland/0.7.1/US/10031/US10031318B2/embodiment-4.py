"""US10031318B2/embodiment-4: miniature camera lens, 6 elements, 4.6 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.6 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.376, None),  # 1: stop
    (1.727, 0.644, (1.544, 55.9)),
    (8.485, 0.062, None),
    (13.486, 0.26, (1.66, 20.4)),
    (4.403, 0.259, None),  # 5
    (INF, 0.031, None),
    (11.521, 0.532, (1.544, 55.9)),
    (18.813, 0.416, None),
    (6.502, 0.34, (1.639, 23.3)),
    (4.341, 0.302, None),  # 10
    (2.647, 0.51, (1.544, 55.9)),
    (5.302, 0.293, None),
    (2.85, 0.555, (1.514, 56.8)),
    (1.495, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.404, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.3617, -1.6712e-02, 1.8997e-02, -4.7741e-02, 3.2878e-02, -7.7486e-03, -5.0674e-03, 0.0),
    3: (-42.095, -8.3989e-02, 1.1837e-01, -1.3176e-01, 1.1851e-01, -8.4491e-02, 2.3543e-02, 0.0),
    4: (26.816, -1.157e-01, 2.2639e-01, -2.3589e-01, 2.0044e-01, -1.1378e-01, 3.0114e-02, 0.0),
    5: (-88.743, 7.0987e-02, -8.1657e-02, 1.9306e-01, -2.0076e-01, 1.0992e-01, -1.5623e-02, 0.0),
    7: (-20.842, -7.4264e-02, -6.9909e-03, 2.2655e-02, -4.9203e-02, 3.8811e-02, 9.4417e-04, 0.0),
    8: (17.641, -5.7378e-02, 2.4054e-03, 1.4352e-02, -8.6507e-02, 1.2582e-01, -7.6133e-02, 1.9078e-02),
    9: (4.407, -1.0738e-01, 8.7512e-02, -5.865e-02, 6.4362e-03, 1.4098e-03, -1.2081e-04, 0.0),
    10: (-21.784, -1.1871e-01, 5.9289e-02, 1.6128e-02, -4.357e-02, 2.2124e-02, -4.6176e-03, 3.4609e-04),
    11: (-10.272, 4.1893e-02, -1.2308e-01, 6.8068e-02, -1.7152e-02, -4.8239e-04, 9.5646e-04, -1.12e-04),
    12: (-90.0, 1.1118e-01, -1.5302e-01, 8.4993e-02, -2.8556e-02, 5.7259e-03, -6.238e-04, 2.8238e-05),
    13: (-2.0868, -2.5018e-01, 9.9955e-02, -2.1541e-02, 2.8356e-03, -2.2784e-04, 1.038e-05, -2.08e-07),
    14: (-5.7879, -1.176e-01, 4.267e-02, -1.0239e-02, 1.6377e-03, -1.7053e-04, 1.0332e-05, -2.6823e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10031318B2/embodiment-4")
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
