"""Zoom lens, 8 elements, 3.71 to 14.13 mm, f/2.88 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.19  # no value depends on it

POSITIONS = {  # d4, d10, d12, d15
    1: (17.38, 2.0, 1.5, 2.6),
    2: (3.96, 3.94, 3.83, 4.06),
    3: (0.9, 6.1, 7.24, 4.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.46073, 0.000574124, 5.48212e-06, -1.34323e-07, 3.23343e-09),
    3: (-1.07357, 8.16609e-05, 2.25689e-06, -4.23622e-08, 1.25421e-09),
    5: (-0.145216, -0.000405052, -6.18216e-06, -2.26778e-06, 4.37029e-08),
    9: (0.0, 0.000142078, 0.000150416, -3.82692e-05, 7.60454e-06),
    12: (0.0, 0.000754748, -4.37354e-05, 5.4861e-06, -4.29401e-07),
    13: (0.0, -5.13982e-05, 6.60773e-06, -3.18319e-07, 4.87274e-09),
}  # fmt: skip


def rows(d4, d10, d12, d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (99.466, 1.05, 1.864),  # 1
        (5.44, 2.88, None),
        (14.709, 1.5, 2.14352),
        (27.425, d4, None),
        (4.618, 1.56, 1.73077),  # 5
        (17.334, 0.3, None),
        (9.369, 0.8, 1.84666),
        (3.609, 0.3, None),
        (5.716, 1.03, 1.59201),
        (-19.24, d10, None),  # 10
        (446.813, 0.8, 1.68893),
        (10.425, d12, None),
        (26.911, 1.8, 1.7725),
        (-12.058, 0.6, 1.69895),
        (-15.67, d15, None),  # 15
        (INF, 0.3, 1.51633),
        (INF, 0.62, None),
        (INF, 0.5, 1.51633),
        (INF, 0.48, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8482861B2/example-4")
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
