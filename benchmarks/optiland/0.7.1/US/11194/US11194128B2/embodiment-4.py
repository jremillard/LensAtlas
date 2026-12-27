"""US11194128B2/embodiment-4: wide-angle lens, 7 elements, 4 mm, f/2.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4 / 2.33

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.028, 0.409, (1.614, 26)),  # 1
    (4.317, 0.233, None),
    (-100.0, 0.25, (1.669, 19.4)),
    (12.552, 0.026, None),
    (INF, 0.104, None),  # 5: stop
    (33.136, 0.513, (1.544, 56)),
    (-2.361, -0.074, None),
    (INF, 0.104, None),
    (5.908, 0.3, (1.669, 19.4)),
    (3.393, 0.389, None),  # 10
    (-12.685, 0.448, (1.566, 37.4)),
    (-100.0, 0.443, None),
    (-2.981, 1.092, (1.544, 56)),
    (-1.015, 0.03, None),
    (3.07, 0.749, (1.566, 37.4)),  # 15
    (0.958, 1.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.326, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (1.0807, -5.5976e-03, 2.6535e-04, -1.0346e-02, 9.255e-03, -6.9737e-03, 1.7885e-03, 0.0, 0.0, 0.0),
    2: (6.1762, -2.0175e-02, -2.1343e-02, 1.7076e-02, -3.7667e-02, 2.5487e-02, -5.1691e-03, 0.0, 0.0, 0.0),
    3: (-90.0, -8.3123e-02, 1.3976e-02, -4.7589e-04, 1.9595e-02, -1.2336e-02, 1.2094e-03, 0.0, 0.0, 0.0),
    4: (80.917, -9.1613e-02, 1.4465e-02, -3.9225e-02, 1.9814e-01, -2.3542e-01, 1.0406e-01, 0.0, 0.0, 0.0),
    6: (-90.0, -2.4402e-02, -8.1821e-02, 9.5342e-02, -1.527e-01, 1.6705e-01, -9.0039e-02, 0.0, 0.0, 0.0),
    7: (-1.1256, -8.7048e-03, -1.1996e-01, 1.636e-01, -2.0377e-01, 1.4263e-01, -5.0352e-02, 0.0, 0.0, 0.0),
    9: (-8.7129, -7.9481e-02, -1.4121e-02, -8.0872e-03, 4.7559e-02, -6.4736e-02, 3.6694e-02, -8.1995e-03, 0.0, 0.0),
    10: (-15.977, -4.7145e-02, 2.8886e-02, -7.239e-02, 9.3243e-02, -6.8438e-02, 2.757e-02, -4.7268e-03, 0.0, 0.0),
    11: (55.855, -7.4459e-02, 2.2905e-02, -2.7117e-02, 2.2045e-02, -1.4114e-02, 8.8539e-03, -2.181e-03, 0.0, 0.0),
    12: (90.0, -6.9436e-02, 2.9485e-02, -3.2482e-02, 1.9258e-02, -9.233e-03, 2.7792e-03, -3.2022e-04, 0.0, 0.0),
    13: (-0.25029, -6.2243e-03, 3.1355e-02, -5.5807e-02, 6.3835e-02, -4.6397e-02, 1.9883e-02, -4.7743e-03, 5.8844e-04, -2.872e-05),
    14: (-3.7896, -1.3543e-01, 1.2055e-01, -9.9746e-02, 6.0437e-02, -2.4319e-02, 6.2584e-03, -9.482e-04, 7.2711e-05, -1.9445e-06),
    15: (-0.58377, -5.8867e-02, 1.2249e-02, -3.1298e-03, 5.1349e-04, -1.1529e-05, -1.3263e-05, 2.5735e-06, -1.9818e-07, 5.6109e-09),
    16: (-4.3207, -2.1415e-02, 4.7873e-03, -1.1893e-03, 2.3534e-04, -3.303e-05, 3.0784e-06, -1.8191e-07, 6.1917e-09, -9.2317e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11194128B2/embodiment-4")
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
