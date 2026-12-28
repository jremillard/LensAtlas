"""US10502931B2/embodiment-8: miniature camera lens, 7 elements, 4.46 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.46 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.661, 0.177, (1.639, 23.2)),  # 1
    (22.859, 0.053, None),
    (2.609, 0.267, (1.544, 55.9)),
    (2.714, 0.275, None),
    (INF, 0.092, None),  # 5: stop
    (2.38, 0.824, (1.544, 55.9)),
    (-6.598, 0.051, None),
    (24.553, 0.712, (1.671, 19.5)),
    (3.515, 0.398, None),
    (5.961, 0.267, (1.511, 56.8)),  # 10
    (4.616, 0.358, None),
    (8.3, 0.995, (1.544, 55.9)),
    (-2.147, 0.411, None),
    (-4.801, 0.448, (1.534, 55.9)),
    (1.867, 0.4, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.262, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-34.934, 6.7354e-03, -1.2806e-02, 7.5696e-03, -1.1094e-03, 0.0, 0.0, 0.0),
    2: (-42.229, 8.9869e-03, -1.6777e-02, 9.5872e-03, -1.3135e-03, 0.0, 0.0, 0.0),
    3: (-0.88012, -5.7022e-02, 1.8073e-02, -1.6556e-02, 4.7881e-03, 0.0, 0.0, 0.0),
    4: (-0.5718, -9.8243e-02, 3.596e-02, -2.1159e-02, 6.1334e-03, 0.0, 0.0, 0.0),
    6: (-5.6518, 9.3666e-03, -1.4238e-02, 2.8342e-03, -6.2964e-04, 0.0, 0.0, 0.0),
    7: (-90.0, -3.7682e-02, -1.4261e-02, 1.353e-02, -5.4354e-03, 6.5566e-04, 0.0, 0.0),
    8: (-27.82, 4.4672e-03, -2.667e-02, 2.7706e-02, -1.1612e-02, 2.2085e-03, -1.138e-04, 0.0),
    9: (3.6556, -2.9255e-02, 1.6776e-02, -1.472e-02, 8.9558e-03, -2.0076e-03, 0.0, 0.0),
    10: (-89.992, -7.3597e-02, -4.9627e-03, 2.99e-02, -6.3732e-03, -4.1913e-04, 0.0, 0.0),
    11: (-18.543, -8.6835e-02, 1.5225e-02, 4.0614e-03, 1.3227e-02, -7.7922e-03, 1.1034e-03, 0.0),
    12: (11.565, 6.2553e-03, -2.8197e-02, 6.9331e-03, 3.9998e-03, -3.137e-03, 8.2779e-04, -8.2439e-05),
    13: (-5.4313, 4.813e-02, -5.8892e-02, 2.9547e-02, -1.1715e-02, 3.2458e-03, -5.6477e-04, 4.927e-05),
    14: (-32.574, -6.2446e-02, -4.6059e-02, 4.1114e-02, -1.6148e-02, 3.0402e-03, -2.0182e-04, -2.066e-06),
    15: (-4.6563, -7.8432e-02, 2.8195e-02, -7.36e-03, 1.3201e-03, -1.7136e-04, 1.432e-05, -5.5181e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10502931B2/embodiment-8")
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
