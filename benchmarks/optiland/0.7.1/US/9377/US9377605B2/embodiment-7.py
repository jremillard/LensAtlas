"""US9377605B2/embodiment-7: wide-angle lens, 6 elements, 2.32 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.32 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.5845, 0.3, (1.633, 23.6)),  # 1
    (1.306, 0.3, None),
    (INF, 0.009, None),  # 3: stop
    (16.054, 0.5, (1.546, 55.9)),
    (-1.4885, 0.03, None),  # 5
    (-4.6927, 0.28, (1.607, 26.6)),
    (3.4887, 0.08, None),
    (8.5597, 0.52, (1.546, 55.9)),
    (-21.8717, 0.15, None),
    (-3.6726, 0.87, (1.546, 55.9)),  # 10
    (-0.761, 0.03, None),
    (1.294, 0.46, (1.633, 23.6)),
    (0.5896, 0.46, None),
    (INF, 0.21, (1.517, 64)),
    (INF, 0.65, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-2.783, 2.5761e-01, 5.1068e-02, 2.0377e-01, 8.9222e-02, -5.1834e-01, 9.803e-01, 0.0, 0.0),
    2: (-6.8391, 7.1777e-01, -1.0161e-01, 6.9758e-01, 5.7219e+00, -1.9247e+01, 4.0128e+01, 0.0, 0.0),
    4: (-90.0, -8.6107e-02, 8.2461e-01, -1.2984e+01, 9.4501e+01, -3.552e+02, 5.153e+02, 0.0, 0.0),
    5: (0.922, -8.6392e-02, -1.7105e-01, -1.5006e-01, -7.0626e-01, -2.4378e+00, 2.1016e+00, 0.0, 0.0),
    6: (14.9787, -2.2526e-01, 2.5461e-01, -5.3153e-01, 1.9444e-01, -2.4506e+00, 2.8406e+00, 0.0, 0.0),
    7: (-51.8261, -9.8955e-02, 1.1107e-01, -5.3378e-03, -2.1776e-01, 2.1466e-01, -8.4024e-02, 0.0, 0.0),
    8: (-17.0032, -1.0146e-01, 1.0763e-01, -2.8713e-02, 2.5466e-02, -4.7849e-02, 1.9519e-02, 0.0, 0.0),
    9: (90.0, -1.2115e-01, 5.3187e-02, -4.58e-02, -4.03e-03, 2.9359e-02, -1.2235e-02, 0.0, 0.0),
    10: (-55.661, -1.102e-01, 2.0188e-02, -1.4267e-02, -2.715e-02, 1.7017e-02, 1.3235e-02, -1.0527e-02, 0.0),
    11: (-2.7239, -1.3449e-01, 3.3613e-02, -4.6607e-03, -6.3864e-03, -9.7244e-04, 1.9294e-03, 4.707e-04, 0.0),
    12: (-6.0822, -1.1543e-01, 4.0408e-02, -4.5544e-02, 3.2087e-02, -5.2266e-03, -8.8297e-03, 5.4265e-03, -9.6444e-04),
    13: (-3.5101, -1.2208e-01, 5.6119e-02, -1.93e-02, 2.609e-03, 4.5725e-04, -2.2355e-04, 3.0121e-05, -1.4485e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9377605B2/embodiment-7")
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
