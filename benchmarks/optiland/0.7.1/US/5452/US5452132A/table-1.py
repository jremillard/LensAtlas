"""Projection lens for a television tube, 87.36 mm, F/1.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-7.524222, 2.02799e-06, -2.85342e-09, 9.3992e-13, -1.05716e-16, 3.76524e-21, 6.78344e-25, -2.91819e-28, -1.65835e-32, -3.45738e-35),
    2: (-0.786503, -8.57887e-07, -1.28715e-09, 4.87108e-13, 4.42591e-18, -3.37628e-21, -1.42865e-24, -4.30969e-29, 5.68213e-31, -1.19891e-34),
    3: (-0.658142, 8.4925e-08, 1.38358e-10, 1.82126e-15, -3.84915e-17, -6.0714e-22, -2.10446e-24, 5.6082e-28, 4.69269e-31, 5.82197e-34),
    4: (-0.093021, -1.29114e-07, -4.99466e-11, -4.90575e-15, 9.92677e-18, 1.24225e-21, 5.67155e-25, 1.60732e-28, 3.52458e-31, -2.27794e-35),
    5: (10.238331, -2.8116e-07, -1.53968e-11, 4.47461e-14, 3.35704e-17, 8.89368e-20, -4.33647e-23, -1.37988e-28, 3.18175e-31, -2.47199e-33),
    6: (-11.092525, 8.22777e-07, 3.00587e-10, 6.31957e-14, -1.98053e-17, -7.37706e-20, 9.56694e-23, 4.23034e-26, 2.53309e-30, -2.33626e-32),
    7: (-9.985179, 5.60533e-07, 8.7492e-11, 5.4959e-15, 1.45511e-17, -6.14364e-20, 1.11382e-23, 2.07916e-27, -3.77113e-30, 2.43933e-33),
    8: (-0.167637, -1.28042e-07, 1.55867e-10, -1.02839e-13, -1.39444e-17, 8.26265e-20, -7.25999e-23, -2.07671e-26, 4.45427e-31, -5.25137e-34),
    9: (-0.39, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-0.59, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (61.594, 6.017, 1.492),  # 1
    (60.495, 23.6477, None),
    (62.462, 25.54, 1.517),
    (-140.833, 4.2986, None),
    (-196.949, 5.0, 1.722),  # 5
    (70.203, 1.3936, None),
    (65.339, 18.72, 1.639),
    (-94.176, 46.5736, None),
    (-45.257, 4.1, 1.492),
    (-47.1, 10.094, 1.492),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5452132A/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
