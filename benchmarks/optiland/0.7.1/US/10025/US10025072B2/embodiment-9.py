"""US10025072B2/embodiment-9: wide-angle lens, 6 elements, 1.8 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.8 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.038, None),  # 1: stop
    (13.538, 0.303, (1.57, 58)),
    (-12.401, 0.078, None),
    (6.427, 0.271, (1.57, 58)),
    (-8.719, -0.123, None),  # 5
    (INF, 0.168, None),
    (1.967, 0.21, (1.614, 25.9)),
    (3.131, 0.146, None),
    (-1.127, 0.646, (1.57, 58)),
    (-0.87, 0.03, None),  # 10
    (84.612, 0.3, (1.68, 18)),
    (1.362, 0.062, None),
    (0.481, 0.35, (1.57, 58)),
    (0.648, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.195, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-48.657, -3.0387e-01, -6.048e-01, 1.6863e+00, -1.8037e+01, 0.0, 0.0, 0.0),
    3: (-89.337, -7.629e-01, -1.5796e+00, -4.9293e+00, 7.3418e+00, 0.0, 0.0, 0.0),
    4: (-33.459, -3.9579e-01, 2.5539e+00, -4.1593e+01, 1.3839e+02, -2.5752e+02, 0.0, 0.0),
    5: (-34.59, -1.0077e+00, 5.2564e+00, -1.7171e+01, 1.6996e+01, -5.609e+00, 0.0, 0.0),
    7: (-45.202, -9.0826e-01, -4.3957e-01, -7.0946e+00, 3.1252e+01, -3.7246e+01, 1.3382e+01, 0.0),
    8: (-25.537, -1.8697e-01, -1.965e+00, 5.4713e+00, -6.2326e+00, 3.0537e+00, -5.3372e-01, 0.0),
    9: (-21.365, -1.9222e+00, 9.3428e+00, -1.9922e+01, 2.3709e+01, -1.6e+01, 5.563e+00, -7.5969e-01),
    10: (-1.3405, -7.9082e-01, 2.3539e+00, -5.5098e+00, 8.378e+00, -6.5968e+00, 2.495e+00, -3.6176e-01),
    11: (-1.0, 7.2107e-01, -1.6303e+00, 1.6298e+00, -9.3901e-01, 3.0026e-01, -5.2094e-02, 4.0869e-03),
    12: (-19.952, 6.7915e-01, -1.44e+00, 1.3308e+00, -6.8066e-01, 1.9596e-01, -2.9542e-02, 1.8e-03),
    13: (-2.3033, -5.5741e-01, 7.3272e-01, -6.1364e-01, 2.7391e-01, -6.4231e-02, 7.4921e-03, -3.4263e-04),
    14: (-1.5282, -8.1078e-01, 8.108e-01, -4.2254e-01, 1.0998e-01, -1.2515e-02, 2.0402e-04, 4.1241e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10025072B2/embodiment-9")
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
