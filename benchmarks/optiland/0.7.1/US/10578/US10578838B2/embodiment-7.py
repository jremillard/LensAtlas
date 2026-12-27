"""US10578838B2/embodiment-7: miniature camera lens, 5 elements, 5.12 mm, f/2.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.12 / 2.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.404, None),  # 1: stop
    (1.345, 0.556, (1.545, 56.1)),
    (15.894, 0.03, None),
    (282.311, 0.2, (1.66, 20.4)),
    (3.574, 0.166, None),  # 5
    (INF, 0.318, None),
    (-50.672, 0.386, (1.66, 20.4)),
    (-13.888, 0.285, None),
    (-3.683, 0.25, (1.614, 26)),
    (-3.916, 1.18, None),  # 10
    (-9.8, 0.419, (1.544, 56)),
    (3.14, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.518, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.24597, 4.3306e-03, 5.2044e-02, -7.4108e-02, 6.6749e-02, -9.1206e-03, 0.0, 0.0, 0.0, 0.0),
    3: (-81.872, -8.1484e-03, 1.5824e-01, -2.9077e-01, 3.9546e-01, -2.2835e-01, 0.0, 0.0, 0.0, 0.0),
    4: (90.0, 5.2908e-02, 1.5771e-01, -4.7553e-01, 9.0698e-01, -8.3696e-01, 2.6331e-01, 0.0, 0.0, 0.0),
    5: (-2.51, 9.4133e-02, 3.122e-01, -1.5611e+00, 4.3511e+00, -5.7906e+00, 3.1195e+00, 0.0, 0.0, 0.0),
    7: (-93.353, -4.853e-02, 2.7219e-01, -2.2489e+00, 7.9335e+00, -1.4227e+01, 1.2642e+01, -4.3166e+00, 0.0, 0.0),
    8: (25.627, -8.8092e-02, 8.8941e-02, -1.0442e+00, 2.3972e+00, -2.5362e+00, 9.5069e-01, 1.1482e-01, 0.0, 0.0),
    9: (-83.291, -2.4582e-01, 3.3663e-01, -1.2468e+00, 1.2656e+00, 2.4226e-02, -1.0172e+00, 5.7437e-01, 0.0, 0.0),
    10: (-12.864, -8.327e-03, 8.6702e-02, -4.9679e-01, 8.0421e-01, -5.4771e-01, 1.6683e-01, -1.7896e-02, 0.0, 0.0),
    11: (-83.947, -2.8589e-01, 3.2146e-01, -2.9037e-01, 1.6859e-01, -5.8959e-02, 1.2156e-02, -1.3652e-03, 6.4505e-05, 0.0),
    12: (-45.897, -1.3949e-01, 1.0162e-01, -5.4255e-02, 1.2277e-02, 2.1728e-03, -2.1612e-03, 5.8597e-04, -7.4752e-05, 3.8163e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10578838B2/embodiment-7")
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
