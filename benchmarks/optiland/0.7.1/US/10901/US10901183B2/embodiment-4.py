"""US10901183B2/embodiment-4: miniature camera lens, 7 elements, 3.35 mm, f/1.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.35 / 1.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.296, None),  # 1: stop
    (1.495, 0.549, (1.544, 55.9)),
    (4.95, 0.073, None),
    (7.118, 0.24, (1.66, 20.4)),
    (4.513, 0.262, None),  # 5
    (8.756, 0.367, (1.544, 55.9)),
    (-564.535, 0.171, None),
    (-2.054, 0.32, (1.584, 28.2)),
    (-2.196, 0.044, None),
    (-8.489, 0.242, (1.669, 19.5)),  # 10
    (-8.277, 0.05, None),
    (2.378, 0.768, (1.544, 55.9)),
    (2.135, 0.549, None),
    (2.376, 0.398, (1.566, 37.4)),
    (1.532, 0.19, None),  # 15
    (INF, 0.18, (1.517, 64.2)),
    (INF, 0.085, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.81446, 2.8138e-02, 1.0401e-02, 2.0055e-02, -5.0648e-02, 1.7204e-02, 6.5058e-02, -6.9104e-02),
    3: (-47.079, -9.6169e-02, -7.6591e-03, 7.4889e-01, -2.3836e+00, 3.6347e+00, -2.8495e+00, 8.7525e-01),
    4: (6.2918, -2.2265e-01, 2.5879e-01, 5.9818e-01, -2.6492e+00, 4.3821e+00, -3.5307e+00, 1.1227e+00),
    5: (-0.47528, -1.4169e-01, 3.5795e-01, -3.7258e-01, 5.2815e-01, -1.033e+00, 1.2012e+00, -4.7102e-01),
    6: (-63.592, -1.8634e-01, 3.5813e-01, -2.3159e+00, 7.3776e+00, -1.241e+01, 1.0325e+01, -3.2763e+00),
    7: (90.0, 2.6825e-02, -5.2015e-01, 3.9136e-01, 6.5758e-01, -1.6023e+00, 1.2341e+00, -3.1217e-01),
    8: (1.2239, 3.1063e-01, -9.2954e-01, 6.1385e-01, 1.4305e+00, -2.7937e+00, 1.9e+00, -4.7914e-01),
    9: (-3.8833, -4.2726e-01, 1.0152e+00, -1.7874e+00, 2.1604e+00, -1.5159e+00, 5.5342e-01, -8.0679e-02),
    10: (25.577, -4.309e-01, 1.3719e+00, -2.2321e+00, 2.1513e+00, -1.2509e+00, 3.9897e-01, -5.2801e-02),
    11: (-17.187, 1.6589e-01, -3.4576e-01, 3.6167e-01, -2.1634e-01, 7.1859e-02, -1.2019e-02, 7.6274e-04),
    12: (-1.0479, 4.2476e-02, -3.1199e-01, 2.9504e-01, -1.5183e-01, 4.4181e-02, -6.5866e-03, 3.8337e-04),
    13: (-31.236, 6.6852e-02, -1.0743e-01, 5.0811e-02, -1.3364e-02, 1.614e-03, -1.4576e-05, -8.1483e-06),
    14: (-2.6699, -3.8875e-01, 2.1511e-01, -6.9327e-02, 1.3924e-02, -1.6657e-03, 1.0779e-04, -2.9032e-06),
    15: (-5.2412, -1.3692e-01, 3.0022e-02, 2.3085e-03, -1.9454e-03, 3.109e-04, -2.0809e-05, 5.0392e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10901183B2/embodiment-4")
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
