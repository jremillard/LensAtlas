"""US10627603B2/embodiment-8: miniature camera lens, 6 elements, 8.22 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.22 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.74, None),  # 1: stop
    (3.006, 1.055, (1.544, 55.9)),
    (-131.769, 0.452, None),
    (-51.9, 0.703, (1.544, 55.9)),
    (-11.025, 0.1, None),  # 5
    (5.968, 0.451, (1.688, 18.7)),
    (2.227, 1.975, None),
    (-20.342, 0.784, (1.639, 23.3)),
    (-5.722, 0.096, None),
    (4.231, 0.662, (1.544, 55.9)),  # 10
    (2.914, 0.411, None),
    (5.194, 0.644, (1.529, 45.4)),
    (3.601, 0.5, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.76, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.071587, -1.0639e-03, 3.0041e-04, -2.2761e-05, -7.963e-06, 1.7763e-06, 0.0, 0.0),
    3: (90.0, -6.2162e-03, 4.9691e-03, -1.6376e-03, 2.8641e-04, -2.0146e-05, 0.0, 0.0),
    4: (64.481, -8.2423e-03, 1.5374e-02, -8.2398e-03, 2.4579e-03, -3.7576e-04, 2.306e-05, 0.0),
    5: (-58.154, 2.1409e-02, -8.3813e-03, 2.1183e-03, -8.3672e-04, 4.1072e-04, -6.6111e-05, 0.0),
    6: (-42.362, 8.1735e-03, -2.2862e-02, 1.0876e-02, -3.0813e-03, 6.9941e-04, -8.8291e-05, 0.0),
    7: (-1.479, -3.0842e-02, 5.9605e-03, -3.8378e-04, 5.6917e-04, -1.3496e-04, 0.0, 0.0),
    8: (78.812, 9.4731e-03, 1.535e-04, -3.1011e-04, 6.3018e-05, 6.5525e-06, 0.0, 0.0),
    9: (-0.29866, -3.8948e-02, 3.4983e-02, -1.6358e-02, 4.5874e-03, -7.854e-04, 7.5471e-05, -2.6966e-06),
    10: (-18.545, -5.9243e-02, 2.8058e-02, -1.0815e-02, 2.1475e-03, -2.6294e-04, 1.2524e-05, 8.3602e-07),
    11: (-4.396, -4.2737e-02, 1.4699e-02, -2.1149e-03, -2.7748e-04, 1.3618e-04, -1.7259e-05, 7.6131e-07),
    12: (-0.055517, -9.0637e-02, 3.2587e-02, -6.9886e-03, 9.3166e-04, -7.2008e-05, 2.9486e-06, -7.1409e-08),
    13: (-14.323, -5.1312e-02, 1.4986e-02, -3.3297e-03, 4.2431e-04, -3.0609e-05, 1.9332e-06, -1.0184e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627603B2/embodiment-8")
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
