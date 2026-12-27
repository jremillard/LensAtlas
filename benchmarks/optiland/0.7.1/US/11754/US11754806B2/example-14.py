"""US11754806B2/example-14: miniature camera lens, 8 elements, 7.52 mm, f/3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.52 / 3.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.258, 0.3, (1.6707, 19.2)),  # 1
    (2.641, 0.383, None),
    (INF, -0.28, None),  # 3: stop
    (2.188, 0.649, (1.5445, 56.4)),
    (1.604, 0.058, None),  # 5
    (1.578, 1.098, (1.5445, 56.4)),
    (-14.79, 0.023, None),
    (3.184, 0.249, (1.6707, 19.2)),
    (2.107, 0.969, None),
    (-476.847, 0.437, (1.6503, 21.5)),  # 10
    (6.772, 0.141, None),
    (17.128, 0.549, (1.5348, 55.7)),
    (13.121, 0.298, None),
    (256.976, 0.462, (1.6707, 19.2)),
    (-97.08, 0.421, None),  # 15
    (4.831, 0.578, (1.5348, 55.7)),
    (3.855, 0.98, None),
    (INF, 0.133, (1.5168, 64.2)),
    (INF, 0.429, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, -1.554e-02, -3.24e-02, 2.191e-02, -1.483e-02, 7.139e-03, -2.092e-03, 2.906e-04, 7.663e-05, -3.04e-05),
    2: (0.0, -3.798e-02, -2.308e-02, 1.478e-02, -1.372e-02, 1.06e-02, -5.476e-03, 1.768e-03, -1.192e-04, -5.791e-05),
    4: (-4.436, 8.64e-03, -3.946e-03, 5.117e-02, -8.632e-02, 7.314e-02, -3.64e-02, 1.046e-02, -1.315e-03, -7.716e-05),
    5: (-1.141, -1.855e-01, 1.241e-01, -6.452e-02, 1.89e-02, 7.584e-03, -1.286e-02, 3.864e-03, -1.863e-03, 6.22e-04),
    6: (-3.488, -4.769e-02, 1.368e-02, 3.635e-02, -6.306e-02, 5.816e-02, -3.15e-02, 9.017e-03, -2.927e-03, 1.941e-04),
    7: (-23.32, 2.971e-02, -9.528e-02, 1.392e-01, -1.243e-01, 9.803e-02, -4.844e-02, 8.265e-03, -6.865e-03, 2.372e-03),
    8: (-0.2851, -6.349e-02, -4.618e-02, 6.666e-02, -6.587e-02, 5.144e-02, -2.513e-02, 8.789e-03, -1.579e-02, 5.1e-03),
    9: (-8.307, 2.263e-02, -6.788e-03, -6.69e-02, 1.199e-01, -1.261e-01, 7.127e-02, -2.181e-02, -1.865e-03, 2.854e-03),
    10: (164200.0, -2.109e-01, 5.157e-01, -9.686e-01, 1.198e+00, -9.762e-01, 5.131e-01, -1.705e-01, 3.444e-02, -4.652e-03),
    11: (2.341, -7.386e-01, 1.638e+00, -2.339e+00, 2.153e+00, -1.34e+00, 5.645e-01, -1.537e-01, 2.362e-02, -1.514e-03),
    12: (0.0, -8.995e-01, 1.952e+00, -2.521e+00, 2.055e+00, -1.135e+00, 4.33e-01, -1.091e-01, 1.652e-02, -1.219e-03),
    13: (0.0, 9.162e-03, -1.889e-01, 3.521e-01, -3.945e-01, 2.864e-01, -1.346e-01, 3.918e-02, -6.31e-03, 4.225e-04),
    14: (0.0, 4.016e-01, -7.181e-01, 6.692e-01, -4.301e-01, 1.926e-01, -5.827e-02, 1.109e-02, -1.201e-03, 5.95e-05),
    15: (0.0, 3.114e-01, -4.736e-01, 3.627e-01, -1.827e-01, 6.288e-02, -1.463e-02, 2.19e-03, -1.892e-04, 7.116e-06),
    16: (2.225, -1.535e-01, 6.051e-03, 1.207e-02, -1.974e-03, -5.308e-04, 2.16e-04, -2.873e-05, 1.901e-06, -7.551e-08),
    17: (-50.58, -1.08e-01, 9.581e-03, 7.858e-03, -3.561e-03, 7.969e-04, -1.163e-04, 1.061e-05, -4.932e-07, 6.304e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11754806B2/example-14")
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
