"""Zoom lens, 11 elements, 5.07 to 34.27 mm, f/4.6 to 6.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d8, d13, d16, d20, d22
    1: (0.31, 8.69, 4.36, 5.3, 3.39),
    2: (4.71, 4.28, 1.42, 8.66, 2.98),
    3: (8.71, 0.3, 0.44, 4.22, 8.39),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.238, 9.12122e-05, 0.0, 0.0),
    10: (0.0, -0.000555094, -4.10307e-06, 0.0),
    15: (0.0, -0.000196098, 0.0, 0.0),
    17: (-0.714, 0.00055958, -7.37981e-06, 0.0),
    20: (0.0, 0.00264723, 0.000130494, 2.02589e-05),
}  # fmt: skip


def rows(d8, d13, d16, d20, d22):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (100.0, 0.6, 1.84666),  # 1
        (12.773, 1.9, None),
        (INF, 8.5, 1.883),
        (INF, 0.1, None),
        (47.513, 1.59, 1.497),  # 5
        (-15.875, 0.1, None),
        (14.242, 1.55, 1.6516),
        (-43.375, d8, None),
        (-34.073, 0.3, 1.8061),
        (5.225, 1.27, None),  # 10
        (-11.529, 0.5, 1.7725),
        (9.772, 1.08, 1.92286),
        (-59.5, d13, None),
        (INF, 0.5, None),
        (7.877, 0.83, 1.7432),  # 15
        (15.992, d16, None),
        (4.468, 3.5, 1.497),
        (-12.269, 0.1, None),
        (12.491, 0.5, 1.84666),
        (4.991, d20, None),  # 20
        (-26.168, 0.5, 1.84666),
        (20.05, d22, None),
        (11.138, 2.59, 1.52542),
        (-12.189, 0.3, None),
        (INF, 1.55, 1.51633),  # 25
        (INF, 0.34, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8599491B2/example-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
print(json.dumps(out))
