"""US8649112B2/embodiment-1: miniature camera lens, 5 elements, 4.61 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.61 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.282, None),  # 1: stop
    (1.35285, 0.493, (1.544, 55.9)),
    (5.9599, 0.07, None),
    (2.81013, 0.24, (1.64, 23.3)),
    (1.48188, 0.335, None),  # 5
    (577.63144, 0.538, (1.544, 55.9)),
    (-2.58488, 0.545, None),
    (-0.54192, 0.24, (1.544, 55.9)),
    (-0.78854, 0.07, None),
    (9.4077, 1.5, (1.544, 55.9)),  # 10
    (-81.0373, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.372, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.356659, -3.67702e-03, 1.67469e-02, -5.06091e-02, 8.25083e-02, -5.52267e-02, 0.0, 0.0),
    3: (0.937809, -2.04986e-02, 4.25767e-02, 2.73708e-02, -1.05083e-01, 0.0, 0.0, 0.0),
    4: (-16.0043, -6.02286e-02, 6.78411e-02, 3.59358e-02, -1.48163e-01, 0.0, 0.0, 0.0),
    5: (-0.659159, -9.32053e-02, 1.96354e-01, -6.25513e-02, 1.19428e-01, 0.0, 0.0, 0.0),
    6: (2.00002, -7.78799e-02, 3.87763e-02, 1.71683e-02, 9.15411e-02, -2.08048e-02, -3.77529e-03, -3.61524e-04),
    7: (2.0, -7.56473e-02, 7.55698e-02, 8.23798e-02, -4.123e-02, 0.0, 0.0, 0.0),
    8: (-1.29328, 2.76599e-01, 2.63747e-02, -3.94709e-02, -6.07634e-02, 1.26448e-02, 0.0, 0.0),
    9: (-1.54006, 2.10996e-01, -1.98068e-02, -2.69406e-02, -7.36789e-03, 3.24229e-03, 0.0, 0.0),
    10: (-50.0, -8.32796e-02, 7.0307e-04, -2.74733e-03, 1.52066e-03, 0.0, 0.0, 0.0),
    11: (-1.0, -1.70494e-02, -3.48853e-03, -1.13191e-04, 7.05033e-05, -2.07615e-07, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649112B2/embodiment-1")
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
