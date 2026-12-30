"""Camera lens, 6 elements, 16.419 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.82  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0004, -0.00013384, -2.6712e-06, -1.7541e-08, -9.6131e-10, 9.0607e-12),
    2: (0.0004, -0.00013375, -3.7233e-06, -7.0089e-08, 8.4213e-10, 7.9111e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.4956, 3.5, 1.59),  # 1
    (13.1776, 0.461, None),
    (22.1628, 1.6857, 1.65),
    (8.4036, 5.9242, None),
    (INF, 0.0, None),  # 5
    (25.0004, 4.7891, 1.74),
    (-14.9738, 0.1, None),
    (9.2999, 3.3107, 1.5),
    (-18.7163, 3.2584, 1.67),
    (6.8644, 0.7613, None),  # 10
    (13.2091, 5.2316, 1.59),
    (22.0033, 0.5, None),
    (INF, 0.55, 1.52),
    (INF, 2.0, None),
    (INF, 0.5, 1.52),  # 15
    (INF, 1.0183, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12422649B2/table-13")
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
# From surface 12, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[11:-1])
print(json.dumps(out))
