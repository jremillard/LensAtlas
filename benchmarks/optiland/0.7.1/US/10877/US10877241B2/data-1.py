"""Zoom lens, 17 elements, 72.1 to 194.99 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d26, d28, d32
    1: (6.26, 9.28, 9.26, 7.95, 13.85, 17.93, 13.337313),
    2: (41.78, 7.16, 12.59, 4.62, 8.82, 17.11, 21.298916),
    3: (66.27, 2.33, 16.02, 1.18, 1.36, 21.65, 29.066521),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.02194e-06, 1.17568e-09, 3.55948e-13, 0.0),
    31: (-0.920301, 3.8528e-06, -4.23759e-09, 2.33288e-11, -5.19248e-14),
    32: (0.0, -7.1242e-07, -2.8146e-09, 8.93827e-12, -2.50517e-14),
}  # fmt: skip


def rows(d6, d11, d14, d17, d26, d28, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (100.939, 7.87, 1.497),  # 1
        (607.683, 0.2, None),
        (110.004, 2.7, 1.6134),
        (53.49, 0.1, None),
        (53.73, 12.43, 1.43875),  # 5
        (3390.259, d6, None),
        (-1019.669, 1.4, 1.59522),
        (67.179, 3.69, None),
        (-87.581, 1.4, 1.76385),
        (46.336, 4.29, 1.85478),  # 10
        (332.483, d11, None),
        (INF, 0.5, None),
        (55.423, 7.62, 1.497),
        (-81.526, d14, None),
        (-35.517, 1.5, 1.5927),  # 15
        (67.83, 4.02, 1.84666),
        (-152.316, d17, None),
        (135.33, 1.5, 2.0509),
        (38.052, 8.7, 1.497),
        (-40.283, 1.06, None),  # 20
        (-31.42, 1.5, 1.90043),
        (-42.308, 0.2, None),
        (77.449, 7.14, 1.48749),
        (-50.845, 0.2, None),
        (54.91, 4.18, 1.72916),  # 25
        (361.257, d26, None),
        (122.37, 1.1, 1.59349),
        (25.095, d28, None),
        (-113.404, 3.48, 1.85478),
        (-46.768, 6.58, None),  # 30
        (-23.188, 2.0, 1.58313),
        (-73.788, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10877241B2/data-1")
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
