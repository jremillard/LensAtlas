"""US8325429B2/embodiment-1: miniature camera lens, 5 elements, 3.73 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.73 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.19, None),  # 1: stop
    (1.69294, 0.532, (1.544, 55.9)),
    (-60.4717, 0.047, None),
    (8.9495, 0.282, (1.634, 23.8)),
    (2.62314, 0.442, None),  # 5
    (58.0846, 0.339, (1.634, 23.8)),
    (12.2217, 0.131, None),
    (-3.552, 0.935, (1.544, 55.9)),
    (-0.71707, 0.235, None),
    (-3.9421, 0.301, (1.544, 55.9)),  # 10
    (1.09184, 0.7, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.682, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-8.10665, 1.91928e-01, -2.01628e-01, 1.31541e-01, -1.43715e-02, -7.72332e-02, -1.73849e-02),
    3: (90.0, -3.26738e-02, 6.56168e-03, -1.68746e-01, 3.32806e-01, -3.65876e-01, 1.01183e-01),
    4: (64.858, -2.12839e-02, 2.17279e-02, 2.06424e-01, -6.78007e-01, 7.71699e-01, -3.11666e-01),
    5: (4.57514, -2.22541e-02, 3.33441e-02, 1.19447e-01, -3.39959e-01, 3.08811e-01, -9.18589e-02),
    6: (-77.0066, -1.38774e-01, -2.00667e-01, 2.84994e-01, -2.0106e-01, 7.19074e-02, 0.0),
    7: (44.5761, -6.97096e-02, -1.29208e-01, 1.23307e-01, -4.29266e-02, 1.00218e-02, 0.0),
    8: (5.13714, -1.30036e-02, 9.63682e-02, -1.70331e-01, 1.95467e-01, -9.62172e-02, 1.77806e-02),
    9: (-3.14668, -1.59097e-01, 1.18024e-01, -8.03592e-02, 4.5189e-02, -9.64788e-03, 4.43635e-04),
    10: (-90.0, -2.23063e-02, -1.9596e-02, 8.87509e-03, -5.18297e-04, -1.22345e-04, 1.07831e-05),
    11: (-9.45096, -5.46264e-02, 1.36969e-02, -3.91174e-03, 9.21213e-04, -1.34266e-04, 8.9155e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8325429B2/embodiment-1")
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
