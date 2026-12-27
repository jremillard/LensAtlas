"""US10429611B2/embodiment-6: miniature camera lens, 7 elements, 4.43 mm, f/1.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.43 / 1.72

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4, None),  # 1: stop
    (1.99, 0.46, (1.545, 56)),
    (3.364, 0.088, None),
    (2.546, 0.23, (1.669, 19.5)),
    (1.852, 0.371, None),  # 5
    (INF, -0.264, None),
    (2.72, 0.565, (1.545, 56)),
    (-180.797, 0.448, None),
    (17.629, 0.28, (1.669, 19.5)),
    (7.706, 0.255, None),  # 10
    (-3.92, 0.432, (1.584, 28.2)),
    (-5.042, 0.05, None),
    (1.364, 0.32, (1.544, 56)),
    (1.892, 0.742, None),
    (3.987, 0.368, (1.544, 56)),  # 15
    (1.555, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.238, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.84184, 8.529e-03, 3.0822e-03, -5.8328e-03, -1.0635e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.89591, -6.6499e-02, 1.5666e-01, -2.2321e-01, 1.3726e-01, -3.1117e-02, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, -1.7397e-01, 3.0173e-01, -4.0649e-01, 2.9658e-01, -9.7678e-02, 1.0232e-02, 0.0, 0.0, 0.0),
    5: (-5.3239, -1.1355e-01, 2.9503e-01, -5.1536e-01, 4.8717e-01, -2.1988e-01, 3.6955e-02, 0.0, 0.0, 0.0),
    7: (0.0, -8.1037e-02, 1.6539e-01, -2.9099e-01, 2.8662e-01, -1.3004e-01, 2.2219e-02, 0.0, 0.0, 0.0),
    8: (-1.0, -2.3756e-02, -3.0799e-02, 9.8035e-02, -1.4259e-01, 1.191e-01, -5.0155e-02, 8.1606e-03, 0.0, 0.0),
    9: (-1.0, -1.1018e-01, -4.3332e-02, -2.6545e-02, 1.4017e-01, -1.2584e-01, 4.897e-02, -8.265e-03, 0.0, 0.0),
    10: (-0.00000000000000094459, -2.5922e-02, -1.4732e-01, 2.0621e-01, -2.1865e-01, 1.6767e-01, -7.0767e-02, 1.2049e-02, 0.0, 0.0),
    11: (-83.364, 4.5165e-02, -2.5259e-02, 1.1089e-02, -4.1368e-02, 3.6508e-02, -1.2203e-02, 1.2328e-03, 0.0, 0.0),
    12: (-28.494, -1.3864e-01, 1.3592e-01, -5.4259e-02, -9.0894e-03, 1.4205e-02, -4.1213e-03, 3.8669e-04, 0.0, 0.0),
    13: (-6.1083, 2.6042e-02, -9.0499e-02, 3.4432e-02, -5.3797e-03, -2.1895e-05, -3.974e-04, 1.2438e-04, 0.0, 0.0),
    14: (-2.0066, 4.5147e-02, -1.3461e-01, 8.7064e-02, -3.1879e-02, 6.9061e-03, -8.2187e-04, 4.1011e-05, 0.0, 0.0),
    15: (-2.2812, -3.549e-01, 2.7175e-01, -1.5124e-01, 5.7311e-02, -1.3733e-02, 1.9775e-03, -1.5666e-04, 5.3494e-06, -1.0876e-08),
    16: (-7.753, -1.8796e-01, 1.4095e-01, -8.1587e-02, 3.2594e-02, -8.8813e-03, 1.586e-03, -1.7422e-04, 1.0563e-05, -2.6883e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10429611B2/embodiment-6")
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
