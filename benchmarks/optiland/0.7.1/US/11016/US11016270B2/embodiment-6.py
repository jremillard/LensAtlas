"""US11016270B2/embodiment-6: miniature camera lens, 7 elements, 4.34 mm, f/1.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.34 / 1.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.436, None),  # 1: stop
    (1.919, 0.339, (1.544, 56)),
    (2.578, 0.063, None),
    (3.204, 0.644, (1.544, 56)),
    (-102.191, 0.03, None),  # 5
    (4.956, 0.2, (1.7, 17.5)),
    (2.858, 0.261, None),
    (INF, 0.118, None),
    (18.729, 0.478, (1.55, 50)),
    (-16.194, 0.236, None),  # 10
    (3.395, 0.2, (1.7, 17.5)),
    (2.505, 0.294, None),
    (46.308, 0.64, (1.566, 37.4)),
    (-1.814, 0.513, None),
    (-2.937, 0.347, (1.544, 56)),  # 15
    (2.463, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.319, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.021602, -6.2062e-03, -2.362e-02, 1.5517e-02, -6.0719e-03, 0.0, 0.0, 0.0),
    3: (0.19929, 4.7877e-03, -1.1989e-01, 1.1802e-01, -3.2299e-02, 0.0, 0.0, 0.0),
    4: (-0.49764, 8.549e-03, -7.1938e-02, 2.7699e-02, 8.1904e-02, -8.3849e-02, 3.1661e-02, -4.5356e-03),
    5: (1.0, -3.3842e-02, 4.1997e-02, -3.5271e-02, 1.1706e-03, 9.0306e-03, -2.3823e-03, 0.0),
    6: (0.9452, -1.0028e-01, 1.13e-01, -9.2221e-02, 3.3025e-02, 8.9503e-03, -5.7063e-03, 0.0),
    7: (0.214, -8.0697e-02, 5.9821e-02, -1.825e-02, -2.2933e-02, 3.5256e-02, -1.0657e-02, 0.0),
    9: (-40.0, -2.0847e-02, -3.7578e-02, 4.9724e-02, -7.8218e-02, 5.2293e-02, -1.1889e-02, 0.0),
    10: (1.0, -8.7134e-02, 1.1018e-01, -1.943e-01, 1.9172e-01, -1.3883e-01, 6.1676e-02, -1.1786e-02),
    11: (-13.895, -3.1864e-01, 3.5573e-01, -4.0762e-01, 3.8814e-01, -2.8107e-01, 1.145e-01, -1.8595e-02),
    12: (-21.607, -1.8347e-01, 9.8027e-02, -4.0658e-02, 8.8508e-03, -6.4143e-03, 2.2612e-03, 0.0),
    13: (-40.0, -1.0946e-02, -1.2968e-02, -5.1283e-02, 5.4004e-02, -2.3398e-02, 3.7168e-03, -1.1895e-04),
    14: (-3.1463, 4.5892e-02, -3.7058e-02, -1.1724e-02, 1.2562e-02, -2.6357e-03, 1.2002e-04, 7.6042e-06),
    15: (-0.95744, -5.025e-02, -3.2136e-02, 1.2384e-02, 3.5271e-03, -1.9793e-03, 2.947e-04, -1.485e-05),
    16: (-11.432, -6.7964e-02, 1.6389e-02, -2.5822e-03, 1.8122e-04, 1.0241e-05, -3.7453e-06, 2.4792e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11016270B2/embodiment-6")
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
