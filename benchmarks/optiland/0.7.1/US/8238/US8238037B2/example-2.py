"""Zoom lens, 13 elements, 4.64 to 83.57 mm, f/1.85 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d13, d14, d20, d24, d27, d30
    1: (0.9, 30.7, 16.25, 2.24, 4.46, 4.1, 0.008966),
    2: (35.52, 6.36, 2.11, 6.11, 7.0, 8.88, -0.001404),
    3: (43.01, 1.99, 2.82, 2.27, 16.51, 4.86, 0.014886),
}

ASPHERES = {  # surface: K, A5, A6, A7, A8, A9
    15: (-0.690664, -3.93291e-08, 0.0, -4.98565e-08, 0.0, -4.26333e-10),
    16: (-219.665, 6.85141e-07, 0.0, -8.23653e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d24, d27, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (55.253, 1.75, 2.00069),  # 1
        (39.845, 6.2, 1.497),
        (-1552.738, 0.2, None),
        (42.719, 3.75, 1.60311),
        (133.123, d5, None),  # 5
        (89.992, 1.1, 1.883),
        (11.839, 2.84, None),
        (59.599, 0.9, 1.84666),
        (12.057, 3.79, None),
        (-23.709, 0.8, 1.83481),  # 10
        (200.118, 0.1, None),
        (29.455, 3.0, 1.92286),
        (-38.878, d13, None),
        (INF, d14, None),
        (14.23, 3.15, 1.58313),  # 15
        (-105.52, 5.65, None),
        (82.788, 0.7, 1.84666),
        (13.314, 0.38, None),
        (19.886, 2.2, 1.713),
        (-33.781, d20, None),  # 20
        (INF, 0.6, None),
        (INF, 1.95, None),
        (416.826, 0.7, 1.48749),
        (30.733, d24, None),
        (16.298, 3.25, 1.713),  # 25
        (-22.586, 0.7, 1.84666),
        (-339.548, d27, None),
        (INF, 1.94, 1.51633),
        (INF, 2.0, None),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8238037B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, 0.0, *terms],  # starts with r^1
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
print(json.dumps(out))
