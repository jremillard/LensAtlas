"""US11774728B2/embodiment-3: wide-angle lens, 7 elements, 3.53 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.53 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.5635, 0.339, (1.639, 23.5)),  # 1
    (-6.1814, 0.314, None),
    (INF, -0.225, None),  # 3: stop
    (1.9042, 0.3, (1.639, 23.5)),
    (1.9643, 0.254, None),  # 5
    (10.6055, 0.25, (1.686, 18.4)),
    (10.8139, 0.071, None),
    (INF, -0.034, None),
    (7.2038, 0.799, (1.544, 56)),
    (-2.568, 0.575, None),  # 10
    (-1.4816, 0.339, (1.669, 19.5)),
    (-2.4512, 0.035, None),
    (-4.5032, 0.95, (1.544, 56)),
    (-1.1239, -0.245, None),
    (INF, 0.517, None),  # 15
    (3.3261, 0.528, (1.545, 56.1)),
    (1.0445, 0.617, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.725, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    1: (0.0, 1.444639e-01, -7.87973638e-02, 7.16142214e-02, -5.16080445e-02, 2.503883e-02, -6.81124134e-03, 7.19417462e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-99.0, 1.64545476e-01, -9.30283447e-02, 1.80204909e-01, -2.15494561e-01, 1.59306689e-01, -4.84675055e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.36581, -5.00399708e-02, 4.24091683e-02, 2.10972152e-02, -5.37040302e-02, 7.94717952e-02, -3.16645374e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.47852781e-01, 2.05801658e-01, -1.84721449e-01, 1.15855406e-01, 2.3844557e-02, -1.99756371e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -2.66085322e-02, 4.42509263e-02, -1.77303509e-01, 4.85639338e-01, -9.4157747e-01, 9.00694229e-01, -3.42047181e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -5.55892535e-03, 3.1177085e-02, 4.77898568e-02, -2.2640855e-01, 2.09444017e-01, -7.02966085e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.24313144e-02, 3.51738255e-02, -3.20358872e-04, -7.95695924e-02, 6.66797851e-02, -1.53126795e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -5.65087604e-02, -6.4037375e-02, 1.38114715e-01, -2.29018507e-01, 2.32683226e-01, -1.29119938e-01, 3.02186823e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-0.00723709, -6.02518045e-02, -6.41414872e-02, 3.81722213e-02, 1.63119454e-01, -1.88858024e-01, 8.59436259e-02, -1.45751532e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-0.0487597, 1.95505859e-01, -5.54210318e-01, 5.71114174e-01, -2.18076389e-01, -7.20085211e-02, 1.22268465e-01, -6.29523851e-02, 1.74567878e-02, -2.61911403e-03, 1.65883431e-04, 0.0, 0.0),
    13: (0.0, 2.9684273e-01, -6.31497652e-01, 6.7863422e-01, -4.45495278e-01, 1.89669152e-01, -5.32650697e-02, 9.62450067e-03, -1.01485804e-03, 4.70963562e-05, 0.0, 0.0, 0.0),
    14: (-1.0, 2.16446711e-01, -2.55727772e-01, 2.75400212e-01, -2.53736905e-01, 1.77285474e-01, -8.65025093e-02, 2.86713383e-02, -6.30212518e-03, 8.7636894e-04, -6.96158892e-05, 2.40287645e-06, 0.0),
    16: (0.0, 5.25314934e-02, -2.14160819e-01, 1.8472333e-01, -9.52653163e-02, 3.34169368e-02, -8.29380661e-03, 1.47089195e-03, -1.84954238e-04, 1.60743615e-05, -9.16574099e-07, 3.08046929e-08, -4.61928445e-10),
    17: (-1.0, -2.23902038e-01, 8.21748246e-02, -2.38253519e-02, 5.44140255e-03, -1.00629999e-03, 1.50617473e-04, -1.76146133e-05, 1.52780144e-06, -9.27775238e-08, 3.67354751e-09, -8.43284996e-11, 8.44949956e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11774728B2/embodiment-3")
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
