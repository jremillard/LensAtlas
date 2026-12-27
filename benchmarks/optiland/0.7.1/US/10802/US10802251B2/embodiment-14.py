"""US10802251B2/embodiment-14: camera lens, 5 elements, 10.74 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 10.74 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 5.3, (2, 25.5)),  # 1
    (INF, 1.253, None),
    (INF, -0.423, None),  # 3: stop
    (3.712, 1.948, (1.545, 56)),
    (-3.771, 0.089, None),  # 5
    (-2.498, 1.763, (1.584, 28.2)),
    (10.961, 0.05, None),
    (3.428, 1.22, (1.66, 20.4)),
    (4.174, 0.294, None),
    (INF, 0.056, None),  # 10
    (6.576, 0.381, (1.66, 20.4)),
    (166.731, 0.529, None),
    (-10.869, 0.37, (1.639, 23.3)),
    (13.031, 1.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 2.713, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (0.042907, -2.9374e-03, -1.0943e-03, 5.4994e-04, -3.1288e-04, 7.0967e-05, -7.0316e-06, 0.0),
    5: (-1.4484, 2.1642e-02, -8.246e-03, 3.171e-03, -1.0604e-03, 1.602e-04, -9.1423e-06, 0.0),
    6: (-1.5623, 5.3617e-02, -2.1278e-02, 8.121e-03, -2.2024e-03, 3.1675e-04, -1.958e-05, 0.0),
    7: (35.457, 5.9338e-02, -5.8496e-02, 2.4612e-02, -3.9447e-03, -3.4415e-04, 1.2091e-04, 0.0),
    8: (-0.56789, 1.3054e-02, -3.5524e-02, 1.3506e-02, -3.2156e-04, -1.0088e-03, 2.0002e-04, 0.0),
    9: (-0.11548, -8.2356e-02, 3.8729e-02, -1.7347e-02, 3.6542e-03, -4.1451e-04, 1.1915e-04, 0.0),
    11: (4.1157, -1.0484e-01, 4.4012e-02, 2.6824e-02, -1.8925e-02, -9.4697e-03, 8.4772e-03, -1.5065e-03),
    12: (50.0, -6.3501e-02, 4.6716e-02, 9.2003e-03, 9.5917e-03, -2.8973e-02, 1.4675e-02, -2.2653e-03),
    13: (-12.505, -1.0362e-01, 4.2869e-02, -4.6013e-03, 5.337e-04, -6.3604e-03, 3.6312e-03, -5.647e-04),
    14: (49.872, -8.3831e-02, 3.232e-02, -7.6157e-03, -1.9718e-03, 1.33e-03, -1.8575e-04, -2.3841e-06),
}  # fmt: skip

ELEMENTS = {1: 4, 2: 6, 3: 8, 4: 11, 5: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10802251B2/embodiment-14")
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
