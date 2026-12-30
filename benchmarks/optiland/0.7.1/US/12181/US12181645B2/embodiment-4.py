"""Infrared camera lens, 3 elements, 3.62 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-2.676, -0.077, -0.008605, -0.043, 0.07, -0.021),
    5: (-3.004, -0.09, 0.027, -0.009933, 0.002581, 0.0006543),
    6: (2.388, -0.07, 0.02, -0.001815, -0.0006816, 0.000145),
    7: (-10.057, -0.047, 0.008943, -0.0008531, -0.0001236, 2.592e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.15, None),  # 1
    (2.421, 1.0, 1.73),
    (8.367, 0.96, None),
    (-1.936, 1.02, 1.81),
    (-1.36, 0.1, None),  # 5
    (5.686, 0.83, 1.82),
    (2.171, 0.5, None),
    (INF, 0.3, 1.52),
    (INF, 0.37, None),
    (INF, 0.4, 1.52),  # 10
    (INF, 0.125, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12181645B2/embodiment-4")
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
out["bf"] = focus(lens)
print(json.dumps(out))
