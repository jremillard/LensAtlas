"""Zoom lens, 7 elements, 5.04 to 16.71 mm, f/2.806 to 5.236. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (17.17, 4.75, 0.96, 0.8),
    2: (3.06, 14.45, 1.77, 0.8),
    3: (14.98, 5.15, 1.09, 0.8),
    4: (2.53, 16.27, 1.58, 0.8),
    5: (13.77, 5.43, 1.17, 0.8),
    6: (2.24, 17.49, 1.39, 0.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.025, 0.0016193, -1.7072e-05, 2.7036e-07, -2.1682e-09),
    7: (-87.4358, -9.317e-05, 3.5007e-05, -3.9125e-06, 2.7023e-07),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (118.1976, 1.4, 1.8061),  # 1
        (4.7668, 1.45, None),
        (7.9031, 2.2, 1.84666),
        (23.363, d4, None),
        (INF, 0.2, None),  # 5
        (8.0388, 1.5, 1.58313),
        (-29.611, 0.2, None),
        (5.7475, 1.8, 1.744),
        (23.4773, 0.8, 1.84666),
        (3.9181, 0.8, None),  # 10
        (-25.1787, 1.1, 1.834),
        (-14.5297, d12, None),
        (19.9439, 1.9, 1.755),
        (-33.2754, d14, None),
        (INF, 1.65, 1.54437),  # 15
        (INF, 0.49, None),
        (INF, 0.5, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7088519B2/example-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
print(json.dumps(out))
