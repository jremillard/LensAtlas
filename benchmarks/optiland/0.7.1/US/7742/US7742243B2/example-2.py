"""Projection lens, eight elements, two groups. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-10.17326, 1.74e-05, -1.02e-07, 6.22e-10, -2.15e-12),
    4: (-19.16988, 1.81e-06, 3.9e-08, 3.7e-11, -6.46e-13),
    14: (-91.33926, -0.000121802, 1.14e-06, -1.34e-08, 5.7e-11),
    15: (0.3093345, 8.74e-06, -4.76e-09, 3.04e-10, -3.85e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (56.37951, 1.5, 1.5163),  # 1
    (19.45174, 2.784273, None),
    (67.52031, 4.063589, 1.6073),
    (-35.39937, 1.838138, None),
    (-115.634, 1.5, 1.5225),  # 5
    (12.79318, 4.061006, None),
    (-33.31014, 3.632139, 1.6204),
    (-22.97251, 5.274921, None),
    (47.65653, 3.315928, 1.589),
    (-19.51972, 0.15, None),  # 10
    (INF, 8.758488, None),
    (-24.89886, 1.5, 1.8467),
    (30.70857, 3.418172, None),
    (-50.35514, 7.1, 1.5247),
    (-15.63497, 1.041066, None),  # 15
    (84.05907, 7.926621, 1.6968),
    (-28.60263, 2.135659, None),
    (INF, 22.0, 1.6477),
    (INF, 2.0, None),
    (INF, 0.7, 1.5184),  # 20
    (INF, 1.0, None),
    (INF, 0.7, 1.523),
    (INF, 8.0, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7742243B2/example-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
out["f1"] = focal_length(build(ROWS[0:8], first=1))
out["f2"] = focal_length(build(ROWS[8:17], first=9))
print(json.dumps(out))
