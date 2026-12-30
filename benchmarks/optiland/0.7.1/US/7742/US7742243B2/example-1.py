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
    3: (-10.97392, 1.82963e-05, -9.26848e-08, 5.59189e-10, -1.98742e-12),
    4: (-22.43766, 3.49e-06, 2.72e-08, 7.02e-11, -7.8e-13),
    14: (-79.16789, -0.000108162, 9e-07, -9.89e-09, 3.47e-11),
    15: (0.4065924, 1.07e-05, 8.96e-09, 2.79e-10, -2.67e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (56.088, 1.5, 1.589),  # 1
    (23.041, 2.111, None),
    (66.179, 4.045, 1.6073),
    (-39.229, 2.771, None),
    (-79.672, 1.5, 1.571),  # 5
    (13.178, 3.771, None),
    (-35.77, 3.156, 1.744),
    (-24.669, 5.28, None),
    (43.254, 3.481, 1.589),
    (-19.618, 0.15, None),  # 10
    (INF, 9.834, None),
    (-25.202, 1.5, 1.8467),
    (32.223, 3.46, None),
    (-49.8, 7.1, 1.5247),
    (-16.129, 0.246, None),  # 15
    (72.513, 7.946, 1.6968),
    (-29.765, 2.15, None),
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
    lens = Optic("US7742243B2/example-1")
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
