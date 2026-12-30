"""Zoom lens, 20 elements, 3.4 to 33.26 mm, f/1.65 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 0.17  # no value depends on it

POSITIONS = {  # d6, d13, d21, d30, d40
    1: (0.5, 0.67, 39.48, 9.86, 4.2),
    2: (9.73, 15.64, 15.28, 7.18, 6.88),
    3: (10.5, 27.91, 2.25, 9.86, 4.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    27: (-0.879901, -1.40973e-05, 6.54251e-09, -8.95308e-11),
}  # fmt: skip


def rows(d6, d13, d21, d30, d40):
    """Surfaces 1 to 43: radius, thickness, index."""
    return [
        (85.331, 2.5, 1.883),  # 1
        (31.859, 12.68, None),
        (-228.03, 2.93, 1.92286),
        (-86.36, 3.96, None),
        (-51.285, 1.85, 1.90366),  # 5
        (-156.673, d6, None),
        (100.266, 7.0, 1.804),
        (-74.83, 0.2, None),
        (62.701, 1.49, 2.00069),
        (31.584, 7.01, 1.497),  # 10
        (-226.654, 0.2, None),
        (32.089, 4.2, 1.60311),
        (191.381, d13, None),
        (99.1, 1.0, 1.883),
        (10.315, 3.35, None),  # 15
        (74.292, 0.8, 1.7725),
        (18.909, 2.07, None),
        (-59.384, 0.8, 1.713),
        (65.102, 1.0, None),
        (22.133, 1.98, 1.92286),  # 20
        (115.082, d21, None),
        (INF, 2.75, None),
        (43.028, 1.29, 1.92286),
        (-159.642, 0.7, None),
        (-128.856, 0.9, 2.00069),  # 25
        (18.938, 5.0, None),
        (20.986, 3.43, 1.68893),
        (-34.495, 3.06, None),
        (-156.327, 0.9, 1.6968),
        (43.583, d30, None),  # 30
        (33.344, 4.0, 1.497),
        (-24.923, 0.5, None),
        (37.517, 1.85, 1.59282),
        (-107.865, 0.68, None),
        (-31.636, 0.8, 2.00069),  # 35
        (26.065, 0.69, None),
        (63.525, 2.32, 1.51633),
        (-29.766, 0.49, None),
        (29.808, 2.57, 1.65844),
        (-48.254, d40, None),  # 40
        (INF, 20.0, 1.58913),
        (INF, 3.85, 1.51633),
        (INF, 1.0, None),  # 43
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8477428B2/example-1")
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
# From surface 40, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[39:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 40, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[39:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 40, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[39:-1])
print(json.dumps(out))
