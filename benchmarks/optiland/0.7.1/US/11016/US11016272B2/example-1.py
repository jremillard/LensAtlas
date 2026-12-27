"""US11016272B2/example-1: miniature camera lens, 9 elements, 5.68 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 5.68 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.449, 0.735, (1.5443, 55.9)),  # 1
    (25.25, 0.053, None),  # 2: stop
    (3.873, 0.232, (1.6707, 19.2)),
    (2.549, 0.451, None),
    (29.386, 0.322, (1.5443, 55.9)),  # 5
    (-78.645, 0.164, None),
    (-15.45, 0.368, (1.5443, 55.9)),
    (-14.019, 0.031, None),
    (73.756, 0.335, (1.5443, 55.9)),
    (-22.136, 0.084, None),  # 10
    (10.71, 0.32, (1.5443, 55.9)),
    (8.436, 0.337, None),
    (-3.849, 0.307, (1.6707, 19.2)),
    (-3.685, 0.103, None),
    (5.77, 0.593, (1.5443, 55.9)),  # 15
    (34.237, 0.505, None),
    (12.431, 0.627, (1.5443, 55.9)),
    (2.241, 0.28, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.774, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.1596, -2.809e-05, -1.763e-03, 1.538e-03, -1.234e-03, 3.575e-04, 2.314e-05, -2.293e-05),
    2: (0.0, -2.103e-02, 2.809e-02, -1.854e-02, 6.964e-03, -1.155e-03, -4.096e-05, 1.997e-05),
    3: (-15.92, -3.18e-02, 3.591e-02, -2.036e-02, 7.277e-03, -7.931e-04, -2.521e-04, 3.892e-05),
    4: (-10.55, 2.966e-02, -2e-02, 1.781e-02, -7.661e-03, 2.505e-03, -7.223e-04, 2.167e-04),
    5: (-3340.0, -5.173e-03, -5.96e-03, -4.977e-04, -9.541e-04, 5.056e-04, 3.619e-04, 1.287e-05),
    6: (0.0, -2.367e-02, -4.644e-03, -2.003e-03, -1.931e-04, 3.362e-04, 1.312e-04, 5.003e-05),
    7: (0.0, -1.139e-02, -1.414e-02, 2.12e-03, 2.433e-04, -4.45e-05, 6.296e-05, 1.362e-05),
    8: (0.0, -9.928e-03, -1.849e-02, -3.913e-05, 1.469e-03, 2.732e-05, -2.115e-04, -5.735e-07),
    9: (0.0, -2.701e-02, -1.053e-02, 6.084e-05, -5.033e-04, 5.285e-05, 1.589e-04, -5.141e-05),
    10: (0.0, -1.728e-02, -1.322e-02, -3.89e-04, 1.106e-03, 6.911e-05, -1.77e-04, 5.57e-05),
    11: (0.0, -6.285e-03, -1.675e-02, 1.414e-03, -6.246e-04, -1.6e-05, 1.467e-04, -3.402e-05),
    12: (0.0, -2.921e-02, 1.024e-02, -5.023e-03, -1.718e-03, 1.892e-03, -4.964e-04, 4.178e-05),
    13: (1.722, -1.581e-03, 2.259e-02, -1.508e-02, 5.786e-03, -1.06e-03, 6.904e-05, -4.463e-07),
    14: (-5.681, -1.732e-02, 2.294e-02, -1.17e-02, 3.418e-03, -5.125e-04, 3.017e-05, -2.4e-07),
    15: (-1.545, -8.4e-03, 1.712e-03, -2.78e-03, 5.804e-04, -9.58e-05, 1.11e-05, -4.282e-07),
    16: (0.0, 1.692e-02, -4.024e-03, -6.828e-04, 1.79e-04, -1.078e-05, 1.733e-07, -2.112e-09),
    17: (6.588, -8.207e-02, 1.852e-02, -2.344e-03, 2.14e-04, -1.42e-05, 5.771e-07, -1.023e-08),
    18: (-5.072, -5.346e-02, 1.438e-02, -2.864e-03, 3.587e-04, -2.641e-05, 1.028e-06, -1.607e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11016272B2/example-1")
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
