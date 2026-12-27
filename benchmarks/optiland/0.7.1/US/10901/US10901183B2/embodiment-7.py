"""US10901183B2/embodiment-7: miniature camera lens, 7 elements, 3.41 mm, f/1.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.41 / 1.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.385, None),  # 1: stop
    (1.765, 0.59, (1.545, 56)),
    (6.982, 0.074, None),
    (2.173, 0.22, (1.66, 20.4)),
    (1.601, 0.293, None),  # 5
    (4.314, 0.312, (1.544, 55.9)),
    (5.858, 0.129, None),
    (10.075, 0.496, (1.544, 55.9)),
    (-22.687, 0.175, None),
    (-1.899, 0.22, (1.614, 26)),  # 10
    (-2.196, 0.035, None),
    (3.046, 0.649, (1.544, 55.9)),
    (3.413, 0.209, None),
    (1.518, 0.655, (1.511, 56.8)),
    (1.149, 0.5, None),  # 15
    (INF, 0.18, (1.517, 64.2)),
    (INF, 0.041, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.18056, -2.9218e-02, 1.6301e-01, -4.6581e-01, 7.5666e-01, -7.0032e-01, 3.467e-01, -7.2e-02),
    3: (-86.773, -1.6051e-01, 4.5348e-01, -6.6245e-01, 5.3763e-01, -1.8973e-01, -1.7348e-02, 1.9898e-02),
    4: (-17.671, -1.6068e-01, 3.6675e-01, -3.6293e-01, -8.454e-03, 3.8849e-01, -3.5177e-01, 1.013e-01),
    5: (-11.352, 1.0231e-01, -2.3311e-01, 7.211e-01, -1.278e+00, 1.3079e+00, -7.1235e-01, 1.6297e-01),
    6: (-19.886, -2.4554e-02, 8.8521e-02, -2.3104e-01, 2.7612e-01, -1.7586e-01, 1.4584e-02, 2.3137e-02),
    7: (-39.509, -2.889e-02, -5.5893e-04, 8.6692e-02, -2.8423e-01, 3.4562e-01, -2.1279e-01, 5.2422e-02),
    8: (-62.557, -1.0482e-01, 7.0707e-02, -7.3652e-02, -6.0343e-02, 1.7685e-01, -1.2437e-01, 2.924e-02),
    9: (90.0, -2.6262e-01, 2.0428e-01, -1.3937e-01, 3.3336e-02, 5.1825e-02, -4.7504e-02, 1.1812e-02),
    10: (0.79239, -2.2017e-01, 5.2864e-01, -4.0752e-01, 1.5028e-01, 9.6835e-03, -3.06e-02, 8.2514e-03),
    11: (-7.6371, -1.4974e-01, 1.4895e-01, 5.4556e-02, -1.7946e-01, 1.2372e-01, -3.6417e-02, 3.9875e-03),
    12: (-0.38643, 1.2855e-03, -1.2876e-01, 1.3028e-01, -7.8183e-02, 2.1858e-02, -2.1842e-03, 0.0),
    13: (-90.0, -2.7268e-02, 2.8473e-02, -1.8201e-02, 2.8164e-03, 1.6589e-04, -4.6742e-05, 0.0),
    14: (-3.3476, -4.2711e-01, 2.7473e-01, -1.0774e-01, 2.7041e-02, -4.1053e-03, 3.4086e-04, -1.1884e-05),
    15: (-1.4514, -2.8779e-01, 1.6669e-01, -6.1797e-02, 1.4136e-02, -1.9165e-03, 1.3963e-04, -4.1909e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10901183B2/embodiment-7")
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
