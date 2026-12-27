"""US10838173B2/embodiment-7: miniature camera lens, 7 elements, 4.22 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.22 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.311, None),  # 1: stop
    (2.306, 0.5, (1.545, 56)),
    (17.75, 0.04, None),
    (2.101, 0.24, (1.66, 20.4)),
    (1.523, 0.416, None),  # 5
    (INF, 0.091, None),
    (7.527, 0.276, (1.544, 56)),
    (4.416, 0.126, None),
    (4.976, 0.808, (1.544, 56)),
    (-5.007, 0.219, None),  # 10
    (-1.295, 0.31, (1.66, 20.4)),
    (-1.8, 0.04, None),
    (1.407, 0.364, (1.544, 56)),
    (1.842, 0.653, None),
    (1.76, 0.379, (1.534, 55.9)),  # 15
    (1.211, 0.55, None),
    (INF, 0.285, (1.517, 64.2)),
    (INF, 0.345, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.51143, -2.161e-04, -5.7045e-03, 1.2959e-02, -2.3344e-02, 1.7543e-02, -5.8781e-03, 0.0),
    3: (28.976, -2.4388e-02, 9.3623e-02, -1.3943e-01, 9.7252e-02, -3.4372e-02, 3.7632e-03, 0.0),
    4: (-12.198, 4.3838e-02, -7.725e-03, -2.7683e-02, 1.323e-02, 2.1481e-03, -1.6543e-03, 0.0),
    5: (-3.001, -9.7708e-03, 4.022e-02, -1.798e-02, -2.2625e-02, 2.5187e-02, -6.522e-03, 0.0),
    7: (28.315, -1.0908e-01, 1.1048e-01, -2.251e-01, 2.3214e-01, -1.2873e-01, 2.9323e-02, 0.0),
    8: (-90.0, -7.6995e-02, 2.8844e-02, -1.0988e-01, 9.0697e-02, -2.0458e-02, 1.6207e-04, 0.0),
    9: (-14.825, -1.1999e-01, 1.601e-01, -2.4751e-01, 1.7812e-01, -5.5434e-02, 6.338e-03, 0.0),
    10: (0.58083, -1.7282e-01, 1.8002e-01, -1.0474e-01, 2.6362e-02, -1.8815e-03, 0.0, 0.0),
    11: (-2.5201, -1.5451e-01, 2.5996e-01, -1.9616e-01, 8.6807e-02, -1.9772e-02, 1.7589e-03, 0.0),
    12: (-0.66509, -8.3921e-02, 1.732e-01, -1.3478e-01, 6.1936e-02, -1.4268e-02, 1.3598e-03, -2.4102e-05),
    13: (-4.034, 1.7937e-02, -3.2483e-02, -1.2321e-03, 5.1019e-03, -2.0241e-03, 3.6988e-04, -2.5328e-05),
    14: (-0.74077, 7.5058e-04, -5.7045e-02, 2.5194e-02, -6.3076e-03, 9.7688e-04, -8.5855e-05, 3.1845e-06),
    15: (-10.545, -1.7533e-01, 4.9811e-02, -3.6951e-03, -6.2791e-04, 1.4873e-04, -1.1285e-05, 3.0399e-07),
    16: (-5.3023, -1.2251e-01, 4.4837e-02, -1.1612e-02, 1.9701e-03, -1.9568e-04, 1.0396e-05, -2.3201e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10838173B2/embodiment-7")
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
