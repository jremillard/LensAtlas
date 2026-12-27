"""US9151931B1/embodiment-1: miniature camera lens, 5 elements, 4.01 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.01 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.264, None),  # 1: stop
    (1.455, 0.456, (1.542, 62.9)),
    (17.54, 0.144, None),
    (16.858, 0.24, (1.65, 21.4)),
    (3.103, 0.437, None),  # 5
    (-3.925, 0.651, (1.53, 55.8)),
    (-6.098, 0.257, None),
    (1.943, 0.431, (1.544, 55.9)),
    (28.571, 0.698, None),
    (-2.139, 0.429, (1.53, 55.8)),  # 10
    (5.832, 0.315, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.317, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.33148, 7.1573e-04, 9.769e-03, -1.5301e-03, 1.4098e-02, -4.5389e-03, 2.2113e-02, 1.055e-02),
    3: (-1.0, -2.5328e-03, 2.4091e-02, 1.2689e-02, -1.9008e-02, 2.9005e-02, 3.7437e-02, -3.9497e-02),
    4: (-1.0, -5.0684e-02, 9.5224e-02, -2.6777e-02, -8.6382e-02, 3.5308e-02, 2.1552e-01, -2.8573e-01),
    5: (0.2892, -1.8355e-02, 1.328e-01, -5.6835e-02, 1.0646e-02, 1.1194e-01, -6.1206e-02, 2.342e-02),
    6: (14.524, -1.9831e-01, 2.9167e-01, -8.17e-01, 5.6683e-01, 1.1843e+00, -2.6094e+00, 1.5961e+00),
    7: (17.358, -4.7168e-01, 6.4141e-01, -1.3256e+00, 1.9874e+00, -1.8352e+00, 9.0023e-01, -1.7539e-01),
    8: (-8.6375, -1.045e-01, 7.5493e-02, -1.8112e-01, 1.7401e-01, -9.8537e-02, 3.1084e-02, -4.2357e-03),
    9: (35.643, 9.9012e-02, -7.1448e-02, 5.3782e-03, 1.3016e-02, -6.1362e-03, 1.1256e-03, -7.6431e-05),
    10: (-0.2594, -9.4343e-02, 9.7734e-02, -2.058e-02, -1.2336e-03, 1.1927e-03, -1.8246e-04, 9.4642e-06),
    11: (3.3397, -1.2954e-01, 6.3156e-02, -2.6919e-02, 7.3548e-03, -1.2959e-03, 1.4433e-04, -7.5662e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9151931B1/embodiment-1")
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
