"""Projection television lens, 89.29 mm, F/1.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1105.749  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.1056, -1.48e-06, -1.66e-09, 1.06e-12, -2.59e-16, 2.8e-20, -1.04e-24),
    2: (-1.4803, -6.83e-07, -1.53e-09, 2.36e-12, -1.11e-15, 2.18e-19, -9.87e-24),
    3: (5.7831, 2e-06, 3.58e-10, 5.75e-13, -5.15e-16, 1.05e-19, -1.74e-24),
    4: (15.6998, 1.59e-06, -3.23e-10, 2.13e-13, -1.76e-16, 3.76e-20, -3.76e-25),
    7: (-64750000000000.0, -1.1e-06, 1.6e-09, -2.17e-12, 1.91e-15, -7.74e-19, 8.65e-23),
    8: (1.989, 6.75e-07, 4.32e-10, 1.17e-12, -1.44e-15, 1.04e-18, -2.83e-22),
    9: (-0.0371, 7.47e-07, -1.28e-09, 2.15e-12, -1.39e-15, 4.46e-19, -4.35e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (77.799, 7.64, 1.4924),  # 1
    (145.501, 12.128, None),
    (-238.802, 10.0, 1.4924),
    (-284.661, 8.474, None),
    (67.445, 22.0, 1.59137),  # 5
    (-1119.491, 17.092, None),
    (1620.262, 9.939, 1.4924),
    (-151.434, 27.451, None),
    (-47.722, 5.5, 1.4924),
    (-252.273, 12.6, 1.44703),  # 10
    (INF, 14.1, 1.56232),
    (-350.0, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6768594B2/table-11")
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
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
