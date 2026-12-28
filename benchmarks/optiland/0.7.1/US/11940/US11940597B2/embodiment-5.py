"""US11940597B2/embodiment-5: telephoto lens, 4 elements, 12.1 mm, f/3.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 12.1 / 3.54

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.593, None),  # 1: stop
    (2.756, 1.7, (1.545, 56.1)),
    (100.0, 0.129, None),
    (-100.0, 0.79, (1.639, 23.5)),
    (3.322, 0.31, None),  # 5
    (INF, 1.172, None),
    (4.034, 0.981, (1.66, 20.4)),
    (6.007, 0.21, None),
    (INF, 0.194, None),
    (-6.573, 0.649, (1.544, 56)),  # 10
    (-12.697, 4.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.909, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.15689, -6.815e-04, -1.4168e-04, 9.698e-05, -2.5282e-05, 2.9856e-06, 3.6815e-07, 0.0),
    3: (0.0, 1.0706e-02, -9.5208e-03, 1.5128e-02, -1.1799e-02, 5.1041e-03, -1.1607e-03, 1.1188e-04),
    4: (0.0, 8.3545e-03, -1.1302e-02, 1.8527e-02, -1.5847e-02, 7.4184e-03, -1.8165e-03, 1.8447e-04),
    5: (1.8156, 2.5211e-04, -3.7217e-03, 6.6058e-03, -5.9111e-03, 1.9231e-03, 2.1159e-04, -1.787e-04),
    7: (0.0, 8.3513e-03, -3.6837e-04, 2.2584e-03, -3.0237e-03, 1.8103e-03, -5.7741e-04, 8.169e-05),
    8: (0.0, 1.5231e-02, 1.6132e-03, 1.0388e-03, 5.5471e-03, -1.1114e-02, 6.9069e-03, -1.4873e-03),
    10: (0.0, -2.1471e-02, 2.0843e-03, -7.8798e-03, 2.2036e-02, -2.7074e-02, 1.4306e-02, -2.831e-03),
    11: (0.0, -1.9936e-02, 1.0817e-03, -2.225e-03, 3.4829e-03, -3.3634e-03, 1.4594e-03, -2.3515e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11940597B2/embodiment-5")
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
