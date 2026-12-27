"""US10330891B2/embodiment-3: wide-angle lens, 6 elements, 2.42 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.42 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.838, 0.41, (1.583, 30.2)),  # 1
    (2.33, 0.08, None),
    (INF, 0.061, None),  # 3: stop
    (19.997, 0.489, (1.544, 55.9)),
    (-1.44, 0.037, None),  # 5
    (-2.072, 0.245, (1.66, 20.4)),
    (-59.685, 0.04, None),
    (1.661, 0.28, (1.544, 55.9)),
    (1.958, 0.3, None),
    (-1.423, 0.911, (1.544, 55.9)),  # 10
    (-0.622, 0.04, None),
    (2.16, 0.513, (1.66, 20.4)),
    (0.75, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.284, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.4104, 1.1849e-03, -7.1697e-02, 1.6103e-01, -4.2626e-01, 3.0761e-01, 0.0, 0.0),
    2: (-41.194, 3.3925e-01, -9.1908e-01, 7.9104e-01, 4.7133e-02, 0.0, 0.0, 0.0),
    4: (28.63, -1.2712e-01, 4.1987e-02, -1.2863e+00, 7.4883e-01, 0.0, 0.0, 0.0),
    5: (-3.029, 6.0745e-01, -7.0356e+00, 2.2785e+01, -3.7683e+01, 2.4245e+01, 0.0, 0.0),
    6: (-80.646, 3.9315e-01, -4.9663e+00, 1.4824e+01, -2.329e+01, 1.3866e+01, 0.0, 0.0),
    7: (-42.57, 1.8559e-01, -1.4987e+00, 3.8013e+00, -5.6249e+00, 4.2272e+00, -1.2202e+00, 0.0),
    8: (-27.75, -2.7542e-01, -3.5241e-01, 1.3011e-02, 1.1294e+00, -1.026e+00, 2.671e-01, 0.0),
    9: (-46.178, 1.049e-01, -6.0762e-01, 8.1641e-01, -4.6334e-01, 2.7296e-03, 5.0326e-02, 0.0),
    10: (-1.4644, -2.2235e-01, 1.1285e+00, -1.7177e+00, 1.814e+00, -1.4254e+00, 6.3181e-01, -1.0989e-01),
    11: (-1.3332, 1.8391e-01, -3.5907e-01, 3.3578e-01, -2.3879e-01, 1.6147e-01, -6.3101e-02, 9.3837e-03),
    12: (-89.787, 1.7665e-01, -2.1985e-01, 1.2665e-01, -4.2096e-02, 7.5311e-03, -5.8985e-04, 6.5861e-06),
    13: (-7.0448, 3.9007e-02, -6.0589e-02, 3.034e-02, -8.3487e-03, 1.2837e-03, -1.0335e-04, 3.3717e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10330891B2/embodiment-3")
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
