"""US11125978B2/embodiment-3: wide-angle lens, 7 elements, 4.31 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.31 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.247, 0.292, (1.545, 56.1)),  # 1
    (-3.37, 0.03, None),
    (2.126, 0.547, (1.544, 56)),
    (3.576, 0.164, None),
    (INF, 0.277, None),  # 5: stop
    (33.758, 0.688, (1.545, 56.1)),
    (-3.804, -0.294, None),
    (INF, 0.621, None),
    (-3.506, 0.424, (1.669, 19.4)),
    (-9.655, 0.391, None),  # 10
    (-3.312, 0.573, (1.566, 37.4)),
    (-24.243, 0.03, None),
    (2.55, 0.744, (1.544, 56)),
    (-3.018, 0.308, None),
    (2.514, 0.54, (1.534, 55.9)),  # 15
    (1.041, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.416, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-21.242, 7.3341e-03, 5.1676e-03, -1.1206e-03, 2.1867e-04, -1.9745e-05, 0.0, 0.0, 0.0, 0.0),
    2: (-27.828, 6.1783e-04, 1.7214e-02, -6.3246e-03, 1.6961e-03, -1.5283e-04, 0.0, 0.0, 0.0, 0.0),
    3: (-0.69498, -1.2062e-02, 1.5905e-03, 5.8845e-03, -2.7756e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (3.1106, -5.5546e-02, 2.2804e-02, -1.5096e-02, 3.1021e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -2.4603e-02, -9.7308e-03, -5.4887e-05, -2.8374e-03, -1.2095e-03, 0.0, 0.0, 0.0, 0.0),
    7: (1.2249, -5.165e-02, 9.1723e-04, -6.5242e-03, 3.4852e-03, -1.6474e-03, 0.0, 0.0, 0.0, 0.0),
    9: (3.1574, -7.4327e-02, -4.7522e-02, 9.6399e-02, -7.8946e-02, 3.1972e-02, -4.7925e-03, 0.0, 0.0, 0.0),
    10: (0.0, -2.3631e-02, -2.1563e-02, 2.6224e-02, -1.4036e-02, 3.265e-03, -2.246e-04, 0.0, 0.0, 0.0),
    11: (-13.054, -1.1392e-02, 4.9336e-02, -6.3282e-02, 4.1623e-02, -1.5925e-02, 3.475e-03, -3.9367e-04, 1.7704e-05, 0.0),
    12: (33.031, -1.8679e-01, 1.3814e-01, -7.8716e-02, 3.0941e-02, -7.4936e-03, 1.0733e-03, -8.3802e-05, 2.7507e-06, 0.0),
    13: (-17.975, 4.2469e-02, -1.099e-02, -6.4095e-03, 3.6779e-03, -8.8055e-04, 1.1784e-04, -8.9718e-06, 3.6034e-07, -5.9018e-09),
    14: (-1.0, 2.3797e-01, -1.1787e-01, 3.2998e-02, -6.1593e-03, 7.7023e-04, -6.1811e-05, 2.9721e-06, -7.5481e-08, 7.3504e-10),
    15: (-1.0, -9.8193e-02, 7.767e-03, 1.4671e-03, -3.4263e-04, 2.8458e-05, -1.0377e-06, 4.1103e-09, 7.9148e-10, -1.6541e-11),
    16: (-3.5155, -5.0894e-02, 1.087e-02, -1.9699e-03, 3.0709e-04, -3.4634e-05, 2.5091e-06, -1.0951e-07, 2.6211e-09, -2.6457e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11125978B2/embodiment-3")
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
