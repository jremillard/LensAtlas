"""US10330891B2/embodiment-8: miniature camera lens, 6 elements, 3.29 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.29 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.043, None),  # 1: stop
    (2.96, 0.4, (1.544, 55.9)),
    (-11.862, 0.03, None),
    (-32.493, 0.516, (1.544, 55.9)),
    (-3.208, 0.05, None),  # 5
    (3.967, 0.24, (1.66, 20.4)),
    (1.778, 0.397, None),
    (5.046, 0.264, (1.639, 23.5)),
    (5.242, 0.332, None),
    (-76.201, 0.652, (1.544, 55.9)),  # 10
    (-1.328, 0.351, None),
    (2.529, 0.32, (1.544, 55.9)),
    (0.702, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.254, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-11.191, -5.5418e-02, -3.9164e-02, -3.2376e-01, 9.3809e-01, -1.1734e+00, 6.1527e-01, 0.0),
    3: (-5.1448, -2.1487e-01, 3.7182e-01, -2.3442e-01, 8.7399e-02, -1.6323e-01, 1.2622e-01, 0.0),
    4: (-40.466, -7.5396e-02, 3.8424e-01, -2.5733e-02, -4.3303e-01, 3.2092e-01, -6.4058e-02, 0.0),
    5: (-64.952, -2.2352e-01, 5.33e-01, -1.1428e+00, 1.6575e+00, -1.3004e+00, 3.9534e-01, 0.0),
    6: (-19.137, -1.572e-01, 1.975e-01, -4.8363e-01, 8.9133e-01, -7.8094e-01, 2.4965e-01, 0.0),
    7: (0.24372, -2.1598e-01, 2.4977e-01, -3.8034e-01, 4.7185e-01, -3.1876e-01, 8.5993e-02, 0.0),
    8: (0.19977, -5.6465e-02, -2.5889e-01, 6.2364e-01, -6.7568e-01, 3.556e-01, -7.3054e-02, 0.0),
    9: (5.5806, 1.9136e-02, -4.5395e-01, 6.8827e-01, -5.3274e-01, 2.0703e-01, -3.0898e-02, 3.5438e-04),
    10: (-1.0001, 2.7675e-01, -3.5814e-01, 2.2588e-01, -7.8624e-02, 1.0388e-02, 1.0372e-03, -2.8753e-04),
    11: (-1.5413, 3.5799e-01, -2.689e-01, 8.2765e-02, -1.3616e-03, -5.0157e-03, 1.0902e-03, -7.3801e-05),
    12: (-90.0, -1.8875e-01, 9.9525e-02, -1.3837e-01, 9.5851e-02, -2.9948e-02, 4.4107e-03, -2.522e-04),
    13: (-5.1191, -1.0147e-01, 4.3791e-02, -1.6897e-02, 4.2777e-03, -6.1586e-04, 4.278e-05, -1.0073e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10330891B2/embodiment-8")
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
