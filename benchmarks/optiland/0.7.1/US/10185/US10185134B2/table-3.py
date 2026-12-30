"""Lens in the form of a ball with a negative lens in front, 190 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-2.0115, 2.8555e-05, -8.831e-12, 3.9646e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.336, 3.537, 1.7885),  # 1
    (20.885, 0.01, 1.56),
    (20.875, 1.419, 1.5938),
    (7.075, 3.0, None),
    (3.384, 1.007, 1.5145),  # 5
    (2.377, 0.077, None),
    (2.3, 1.1, 1.883),
    (1.2, 0.005, None),
    (1.195, 2.39, 1.713),
    (-1.195, 0.01, 1.56),  # 10
    (-1.205, 1.348, 2.0033),
    (-2.553, 0.249, None),
    (-2.802, 1.009, 1.5111),
    (-3.811, 1.26, None),
    (-4.898, 1.0, 1.54),  # 15
    (-5.898, 0.01, 1.56),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10185134B2/table-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["image"] = focus(lens)
print(json.dumps(out))
