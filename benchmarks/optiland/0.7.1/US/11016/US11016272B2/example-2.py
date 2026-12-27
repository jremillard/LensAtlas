"""US11016272B2/example-2: miniature camera lens, 9 elements, 6.08 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 6.08 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.334, 0.745, (1.5443, 55.9)),  # 1
    (16.738, 0.021, None),  # 2: stop
    (5.043, 0.285, (1.6707, 19.2)),
    (3.146, 0.524, None),
    (80.262, 0.56, (1.5443, 55.9)),  # 5
    (-41.233, 0.067, None),
    (27.557, 0.369, (1.5443, 55.9)),
    (66.007, 0.323, None),
    (19.502, 0.511, (1.5443, 55.9)),
    (-11.465, 0.254, None),  # 10
    (-2.954, 0.252, (1.6707, 19.2)),
    (-3.217, 0.042, None),
    (-5.926, 0.322, (1.5443, 55.9)),
    (-5.451, 0.031, None),
    (16.055, 0.299, (1.5443, 55.9)),  # 15
    (11.707, 0.54, None),
    (83.889, 0.79, (1.5443, 55.9)),
    (2.873, 0.25, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.635, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.488, -5.227e-03, -3.718e-03, 4.169e-04, 7.015e-05, -8.771e-04, 4.755e-04, -1.018e-04),
    2: (0.0, -4.515e-02, 5.024e-02, -3.097e-02, 8.543e-03, 1.986e-04, -7.102e-04, 1.067e-04),
    3: (-28.68, -2.082e-02, 3.165e-02, -1.242e-02, 1.722e-03, -4.847e-04, 7.671e-04, -2.241e-04),
    4: (-5.582, 1.58e-02, -1.515e-02, 4.259e-02, -4.677e-02, 3.176e-02, -1.26e-02, 2.516e-03),
    5: (0.0, -1.786e-02, -6.527e-03, -2.481e-03, 7.567e-03, -8.257e-03, 3.355e-03, 1.454e-05),
    6: (0.0, -5.176e-02, -2.188e-02, -5.025e-03, 1.134e-02, -2.738e-04, -2.384e-03, 7.13e-04),
    7: (0.0, -3.577e-02, -2.207e-02, 7.948e-03, 1.122e-03, 1.33e-03, 7.454e-05, -2.252e-04),
    8: (0.0, -3.611e-02, 9.891e-03, -4.1e-03, 6.217e-04, 6.418e-04, -4.383e-04, 1.514e-04),
    9: (0.0, -5.604e-02, 5.027e-03, -1.294e-02, 6.302e-03, -2.229e-03, 2.535e-04, 2.055e-05),
    10: (0.0, -2.273e-02, 3.461e-03, -1.281e-03, -2.3e-03, 1.27e-03, -1.944e-04, 1.625e-06),
    11: (-0.04159, -2.244e-02, 1.538e-02, -1.151e-04, -7.55e-04, 1.965e-04, -5.221e-05, 2.364e-06),
    12: (-5.116, -4.191e-02, 1.753e-02, -5.069e-03, 2.133e-03, -4.527e-04, 6.806e-06, 4.074e-06),
    13: (0.0, 3.671e-03, 3.116e-03, -3.195e-03, 3.982e-04, -2.701e-05, 1.442e-05, -1.709e-06),
    14: (0.0, 1.202e-02, -5.005e-03, -4.778e-05, 1.706e-04, -6.53e-06, -7.463e-07, -8.462e-08),
    15: (0.0, -7.208e-03, -5.817e-03, 2.652e-04, 3.604e-04, -1.08e-04, 1.575e-05, -9.747e-07),
    16: (0.0, -1.428e-02, 1.413e-03, -6.5e-04, 1.034e-04, -7.395e-06, 6.189e-07, -4.144e-08),
    17: (0.0, -8.241e-02, 1.935e-02, -1.764e-03, 3.096e-05, 5.837e-06, -3.662e-07, 4.905e-09),
    18: (-7.681, -4.147e-02, 1.063e-02, -1.96e-03, 2.327e-04, -1.632e-05, 6.13e-07, -9.504e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11016272B2/example-2")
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
