"""Miniature camera lens, 6 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.057  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.011535, 0.000262, -0.000324, 2.5e-05, 0.0),
    4: (0.0, 0.003551, 0.016353, -0.015941, 0.014954, -0.004295),
    5: (0.0, -0.024366, 0.010204, -0.004246, 0.00024, 0.0),
    6: (0.0, -0.000494, -0.000707, 0.0, 0.0, 0.0),
    8: (0.0, 0.030207, -0.016653, 0.005933, -0.002546, 0.0),
    9: (0.0, 0.097523, -0.051311, 0.016708, 0.000351, 0.0),
    10: (0.0, 0.059749, -0.038996, 0.011255, 0.001721, 0.0),
    11: (0.0, 0.023319, 0.004766, -0.000966, -0.000139, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.791, 0.796, 1.7725),  # 1
    (2.843, 1.579, None),
    (-36.789, 0.442, 1.5348),
    (1.683, 1.153, None),
    (-14.346, 1.549, 1.6612),  # 5
    (-2.985, 0.868, None),
    (INF, 0.611, None),
    (4.157, 1.046, 1.5348),
    (-1.556, 0.1, None),
    (-1.73, 0.4, 1.6612),  # 10
    (27.47, 0.1, None),
    (7.917, 1.697, 1.755),
    (-3.258, 0.1, None),
    (INF, 0.4, 1.5168),
    (INF, 2.107, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11360285B2/table-13")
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
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
