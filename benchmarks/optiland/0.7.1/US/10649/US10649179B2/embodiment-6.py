"""US10649179B2/embodiment-6: wide-angle lens, 6 elements, 1.96 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1.96 / 2.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.537, 0.29, (1.545, 56.1)),  # 1
    (3.922, 0.38, None),
    (INF, -0.094, None),
    (1.095, 0.294, (1.614, 26)),
    (1.056, 0.22, None),  # 5
    (INF, 0.018, None),  # 6: stop
    (7.942, 0.423, (1.545, 56.1)),
    (-2.347, -0.01, None),
    (INF, 0.097, None),
    (1.576, 0.564, (1.545, 56.1)),  # 10
    (-1.362, 0.127, None),
    (-0.733, 0.27, (1.614, 26)),
    (-2.366, 0.249, None),
    (1.439, 1.059, (1.544, 56)),
    (1.658, 0.35, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.433, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-90.0, 3.9518e-01, -4.3867e-01, 3.5136e-01, -1.7611e-01, 4.9188e-02, -5.7757e-03, 0.0),
    2: (-90.0, 1.3264e+00, -2.4654e+00, 4.4646e+00, -4.7534e+00, 2.4832e+00, -4.4657e-01, 0.0),
    4: (0.0, 1.1274e-02, -1.1371e+00, 3.5494e+00, -9.5389e+00, 1.1237e+01, -4.5597e+00, 0.0),
    5: (-2.0997, 2.6341e-01, -1.7414e+00, 1.3351e+01, -5.0238e+01, 7.8496e+01, 0.0, 0.0),
    7: (-4.1434, -2.2861e-01, -1.291e+00, 6.6395e+00, -2.4178e+01, 2.2674e+01, 0.0, 0.0),
    8: (-0.094913, -1.6234e+00, 5.3124e+00, -1.7149e+01, 3.2222e+01, -3.1217e+01, 0.0, 0.0),
    10: (-26.058, -5.4293e-01, 1.3935e+00, -1.9404e+00, 2.6706e+00, -2.922e+00, 4.5367e-01, 0.0),
    11: (-14.812, -9.1383e-01, 2.9724e-01, 7.7542e+00, -2.6422e+01, 3.5425e+01, -1.8121e+01, 0.0),
    12: (-2.2063, -1.7661e-01, 1.3579e+00, 1.4133e+00, -1.5796e+01, 2.5244e+01, -1.2712e+01, 0.0),
    13: (-1.4343, -1.8693e-01, 2.706e+00, -6.374e+00, 7.3285e+00, -4.5671e+00, 1.4966e+00, -2.0363e-01),
    14: (-18.167, -1.5004e-01, 9.7392e-02, -5.0415e-02, 2.9829e-02, -2.3214e-02, 9.2054e-03, -1.2223e-03),
    15: (-8.1466, -8.0039e-02, 4.7279e-02, -3.5296e-02, 1.8474e-02, -6.0693e-03, 1.0922e-03, -8.3492e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10649179B2/embodiment-6")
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
