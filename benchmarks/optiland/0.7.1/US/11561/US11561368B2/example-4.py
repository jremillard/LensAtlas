"""US11561368B2/example-4: miniature camera lens, 9 elements, 5.6 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.6 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.372, 0.535, (1.5443, 55.9)),  # 1: stop
    (2.325, 0.073, None),
    (2.407, 0.529, (1.5443, 55.9)),
    (-142.442, 0.04, None),
    (10.376, 0.268, (1.6707, 19.2)),  # 5
    (3.707, 0.435, None),
    (11.872, 0.392, (1.5443, 55.9)),
    (15.831, 0.044, None),
    (59.476, 0.357, (1.5443, 55.9)),
    (-369.799, 0.132, None),  # 10
    (-48.234, 0.412, (1.5443, 55.9)),
    (40.036, 0.26, None),
    (17.165, 0.563, (1.5443, 55.9)),
    (-3.893, 0.033, None),
    (29.043, 0.6, (1.6707, 19.2)),  # 15
    (7.343, 0.453, None),
    (3.849, 0.635, (1.5443, 55.9)),
    (1.764, 0.35, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.684, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.8222, 1.816e-04, 5.71e-03, -8.478e-03, 7.283e-03, -3.548e-03, 8.016e-04, -8.042e-05),
    2: (-2.728, -2.889e-02, -9.003e-03, -5.537e-04, 1.198e-03, -2.352e-04, 6.356e-04, -2.256e-04),
    3: (-0.1599, -5.025e-02, -1.557e-02, 2.833e-03, 6.296e-04, 1.837e-03, -3.006e-04, -6.996e-05),
    4: (0.0, 1.141e-02, -8.833e-03, 8.85e-04, 3.653e-03, -2.001e-03, 3.28e-04, 8.753e-05),
    5: (16.55, 7.207e-03, 7.583e-03, -9.383e-03, 4.288e-03, -3.571e-03, 1.715e-03, -2.76e-04),
    6: (-1.359, -1.146e-03, 1.133e-02, -6.377e-03, -5.182e-04, 8.489e-04, 2.089e-04, -9.049e-05),
    7: (68.53, -2.814e-02, -1.76e-02, 8.894e-03, -4.963e-03, -1.37e-03, 1.547e-03, -2.156e-04),
    8: (0.0, -5.725e-02, -1.655e-02, 1.538e-03, -6.833e-04, 8.085e-04, -9.861e-05, 1.311e-05),
    9: (0.0, -6.277e-02, 2.701e-03, -9.653e-05, 2.193e-03, -4.275e-04, 1.62e-05, -2.389e-05),
    10: (0.0, -5.445e-02, -1.246e-02, 1.808e-02, -7.937e-03, 1.938e-03, -2.191e-04, 1.905e-05),
    11: (0.0, -6.123e-02, 1.462e-03, -9.12e-04, 2.095e-03, -3.071e-04, 7.561e-05, -1.762e-05),
    12: (0.0, -4.799e-02, -1.106e-02, 1.849e-02, -7.968e-03, 1.795e-03, -2.312e-04, 1.576e-05),
    13: (-58.5, -4.843e-03, -1.511e-02, 6.533e-03, -2.094e-03, 4.376e-04, -8.16e-05, 6.131e-06),
    14: (-9.904, 3.441e-02, -1.367e-02, -4.788e-04, 1.178e-03, -2.639e-04, 2.111e-05, -4.429e-07),
    15: (0.0, 2.023e-02, -2.481e-02, 9.063e-03, -2.04e-03, 2.84e-04, -2.207e-05, 5.75e-07),
    16: (-1.714, -8.473e-03, -1.0625e-02, 4.244e-03, -8.309e-04, 9.09e-05, -5.212e-06, 1.139e-07),
    17: (-39.13, -5.42e-02, -3.484e-03, 3.768e-03, -6.183e-04, 4.553e-05, -1.623e-06, 2.371e-08),
    18: (-6.217, -3.8135e-02, 6.32e-03, -7.192e-04, 5.327e-05, -2.455e-06, 6.14e-08, -6.04e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11561368B2/example-4")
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
