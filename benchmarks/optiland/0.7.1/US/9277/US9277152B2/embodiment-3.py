"""US9277152B2/embodiment-3: miniature camera lens, 6 elements, 3.53 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.53 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.123, None),  # 1: stop
    (1.79, 0.348, (1.544, 55.9)),
    (2.223, 0.1, None),
    (1.471, 0.387, (1.544, 55.9)),
    (3.125, 0.152, None),  # 5
    (16.25, 0.44, (1.639, 23.5)),
    (3.914, 0.222, None),
    (-5.18, 0.45, (1.544, 55.9)),
    (-1.93, 0.226, None),
    (58.775, 0.37, (1.544, 55.9)),  # 10
    (4.864, 0.094, None),
    (1.935, 0.829, (1.535, 55.7)),
    (1.465, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.267, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-6.9082, 6.2781e-02, 1.0099e-01, -4.597e-01, 5.8586e-01, -3.5217e-01, 0.0, 0.0),
    3: (-1.697, -4.4471e-01, 9.026e-01, -1.8162e+00, 1.9574e+00, -9.2058e-01, 0.0, 0.0),
    4: (0.2466, -4.7464e-01, 7.6312e-01, -1.5016e+00, 1.7605e+00, -1.076e+00, 1.9015e-01, 0.0),
    5: (8.9779, -3.2447e-01, 3.1167e-02, 2.9037e-01, -6.3426e-01, 6.4684e-01, -3.8803e-01, 0.0),
    6: (-10.0, -3.0571e-01, 5.8184e-02, 2.7453e-01, -3.8833e-02, -2.6334e-01, 1.2308e-01, 0.0),
    7: (-4.579, -7.1066e-02, 3.404e-02, 1.3334e-01, -1.5601e-01, 3.1765e-02, 2.5121e-02, 0.0),
    8: (-8.5264, 9.0812e-02, -4.3788e-02, 3.5768e-01, -7.4388e-01, 6.1569e-01, -1.9808e-01, 0.0),
    9: (-10.0, -1.2027e-01, 2.7337e-01, -2.1122e-01, 1.1327e-01, -3.779e-02, 2.6417e-03, 0.0),
    10: (-10.0, 1.4427e-01, -2.4025e-01, 1.4687e-01, -4.544e-02, -6.8289e-03, 4.9654e-03, 0.0),
    11: (1.2262, 1.3188e-01, -3.162e-01, 2.9027e-01, -1.7025e-01, 6.0336e-02, -1.1895e-02, 1.023e-03),
    12: (-1.7774, -1.8063e-01, 3.1558e-02, 1.8119e-02, -1.0389e-02, 2.2099e-03, -2.1136e-04, 6.7471e-06),
    13: (-1.0177, -2.1262e-01, 1.0127e-01, -4.24e-02, 1.2904e-02, -2.4324e-03, 2.4701e-04, -1.0299e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9277152B2/embodiment-3")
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
