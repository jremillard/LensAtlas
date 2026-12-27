"""US10365460B2/embodiment-3: miniature camera lens, 7 elements, 3.87 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.87 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.401, None),  # 1: stop
    (1.942, 0.548, (1.545, 56)),
    (3.854, 0.05, None),
    (2.67, 0.21, (1.66, 20.4)),
    (2.954, 0.429, None),  # 5
    (-36.3, 0.21, (1.66, 20.4)),
    (5.122, 0.02, None),
    (INF, 0.02, None),
    (3.577, 0.554, (1.544, 55.9)),
    (32.258, 0.28, None),  # 10
    (-12.956, 0.477, (1.566, 37.4)),
    (-1.824, 0.05, None),
    (241.331, 0.514, (1.66, 20.4)),
    (7.092, 0.733, None),
    (2.484, 0.36, (1.566, 37.4)),  # 15
    (1.123, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.038, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.21713, -2.9169e-03, -1.2053e-03, 1.7264e-02, -3.2103e-02, 2.5543e-02, -7.901e-03, 1.0571e-04),
    3: (-90.0, -9.8029e-02, 1.976e-01, -1.7945e-01, 9.2899e-02, -2.0712e-02, -3.8762e-03, 2.067e-03),
    4: (-30.632, -1.3743e-01, 2.563e-01, -2.089e-01, 8.896e-02, -8.3585e-03, -9.5976e-03, 3.9777e-03),
    5: (-25.882, 9.896e-04, -2.0849e-02, 1.2886e-01, -1.9579e-01, 1.0634e-01, -7.3522e-03, -9.5946e-03),
    6: (-60.311, -1.1894e-01, -2.835e-02, 1.0646e-01, -2.0366e-01, 1.5009e-01, -4.088e-02, 0.0),
    7: (-45.124, -1.6352e-01, 2.1549e-01, -2.3736e-01, 1.2786e-01, -2.3243e-02, 0.0, 0.0),
    9: (-76.236, -1.6723e-02, 6.0414e-02, -6.454e-02, 2.6468e-02, -2.8534e-03, 0.0, 0.0),
    10: (-51.486, -1.2828e-01, 1.208e-01, -1.22e-01, 8.5025e-02, -3.7251e-02, 7.4905e-03, 0.0),
    11: (26.178, -1.6146e-01, 1.4214e-01, -6.856e-02, 1.9351e-02, -2.4277e-03, 3.3997e-05, 0.0),
    12: (-1.2174, -2.7921e-03, 2.0933e-02, -5.0844e-03, 5.1805e-03, -1.4385e-03, -1.1678e-04, 4.489e-05),
    13: (90.0, 6.572e-02, -6.4717e-02, 1.8635e-02, -1.1524e-03, -9.6761e-04, 1.8365e-04, 0.0),
    14: (5.9174, 4.1774e-03, -2.9107e-02, 8.6132e-03, -7.2022e-04, -3.2799e-04, 9.7157e-05, -7.3936e-06),
    15: (-22.876, -2.134e-01, 1.0811e-01, -4.6204e-02, 1.3371e-02, -2.1813e-03, 1.828e-04, -6.1741e-06),
    16: (-5.6277, -1.0049e-01, 4.7888e-02, -1.5981e-02, 3.2245e-03, -3.7548e-04, 2.3344e-05, -6.0148e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10365460B2/embodiment-3")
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
