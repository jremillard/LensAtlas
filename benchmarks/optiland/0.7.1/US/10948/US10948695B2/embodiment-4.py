"""US10948695B2/embodiment-4: miniature camera lens, 7 elements, 4.15 mm, f/1.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.15 / 1.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4, None),  # 1: stop
    (2.2, 0.561, (1.545, 56)),
    (5.094, 0.03, None),
    (2.286, 0.23, (1.66, 20.4)),
    (1.575, 0.091, None),  # 5
    (2.141, 0.595, (1.544, 55.9)),
    (10.187, 0.07, None),
    (INF, 0.288, None),
    (-14.065, 0.28, (1.66, 20.4)),
    (-17.332, 0.224, None),  # 10
    (-24.046, 0.364, (1.566, 37.4)),
    (-14.06, 0.219, None),
    (2.972, 0.539, (1.66, 20.4)),
    (1.693, 0.159, None),
    (1.999, 0.972, (1.544, 55.9)),  # 15
    (1.884, 0.28, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.239, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.074368, -2.8604e-04, -8.2516e-03, 1.2596e-03, -1.5862e-03, 3.0256e-05, 0.0, 0.0, 0.0, 0.0),
    3: (-59.199, 5.4321e-02, -8.031e-02, 4.9774e-02, -1.6363e-02, 1.9837e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-0.66313, -8.5996e-02, 4.7893e-02, -4.8709e-02, 4.1434e-02, -1.6662e-02, 2.5021e-03, 0.0, 0.0, 0.0),
    5: (-0.7607, -1.3821e-01, 1.1244e-01, -8.8171e-02, 4.5016e-02, -1.077e-02, 9.973e-04, 0.0, 0.0, 0.0),
    6: (-11.064, 8.3038e-02, -7.9534e-02, 9.2011e-02, -7.9459e-02, 3.9663e-02, -7.4806e-03, 0.0, 0.0, 0.0),
    7: (10.0, -1.7705e-02, -1.105e-03, -2.8181e-03, 1.379e-04, -1.8758e-04, 1.0607e-04, 0.0, 0.0, 0.0),
    9: (-90.0, -9.2137e-02, -3.8364e-02, 3.067e-02, -9.0237e-04, -6.6236e-03, 2.8086e-03, -1.8893e-04, 0.0, 0.0),
    10: (-89.403, -7.7388e-02, -1.8092e-02, -8.4475e-02, 2.3088e-01, -2.467e-01, 1.4109e-01, -4.2745e-02, 5.4305e-03, 0.0),
    11: (10.0, -4.9257e-02, 2.8183e-01, -9.8497e-01, 1.8089e+00, -2.0649e+00, 1.4997e+00, -6.7644e-01, 1.7169e-01, -1.8884e-02),
    12: (10.0, -2.6038e-01, 7.6836e-01, -1.5951e+00, 2.0779e+00, -1.7189e+00, 8.9167e-01, -2.7621e-01, 4.4412e-02, -2.4697e-03),
    13: (-90.0, -1.3415e-01, 3.2118e-01, -7.0492e-01, 9.1832e-01, -8.0675e-01, 4.7892e-01, -1.8235e-01, 3.9342e-02, -3.6121e-03),
    14: (-33.315, -1.3566e-01, 2.5254e-01, -2.9058e-01, 1.9464e-01, -8.2238e-02, 2.2298e-02, -3.7657e-03, 3.6046e-04, -1.4925e-05),
    15: (-28.72, -2.9869e-01, 3.5138e-01, -2.7242e-01, 1.3321e-01, -4.0882e-02, 7.8953e-03, -9.3526e-04, 6.2295e-05, -1.7925e-06),
    16: (-8.209, -7.5486e-02, 4.8821e-02, -2.503e-02, 8.73e-03, -2.0224e-03, 3.0345e-04, -2.8169e-05, 1.4635e-06, -3.2448e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10948695B2/embodiment-4")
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
