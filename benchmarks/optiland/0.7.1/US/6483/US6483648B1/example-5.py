"""Zoom lens, 12 elements, 14.38 to 140.892 mm, f/3.788 to 4.448. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.72  # no value depends on it

POSITIONS = {  # d5, d12, d15, d17, d22
    1: (1.2, 23.4, 1.255, 18.979, 32.049),
    2: (21.673, 8.401, 9.983, 12.957, 45.198),
    3: (35.0, 1.122, 38.777, 1.9, 41.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.0707e-05, 5.153e-09, 2.9734e-10, 0.0),
    8: (0.0, -2.2546e-05, -9.6101e-08, -2.4231e-09, 2.29e-11),
    14: (0.0, -2.3976e-05, -3.036e-08, 1.5643e-10, -1.8061e-12),
    21: (0.0, -8.4196e-05, -1.034e-07, 1.648e-09, -5.3645e-13),
    22: (0.0, -6.2003e-05, -4.4676e-08, 1.19e-09, 0.0),
}  # fmt: skip


def rows(d5, d12, d15, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (91.941, 1.5, 1.84666),  # 1
        (47.142, 8.6, 1.60311),
        (-403.678, 0.178, None),
        (40.752, 5.0, 1.497),
        (197.015, d5, None),  # 5
        (103.184, 0.85, 1.7725),
        (14.488, 5.565, None),
        (-22.871, 0.8, 1.79952),
        (44.615, 0.222, None),
        (46.819, 5.678, 1.84666),  # 10
        (-14.396, 0.8, 1.801),
        (356.669, d12, None),
        (INF, 0.8, None),
        (21.174, 3.75, 1.48749),
        (-29.161, d15, None),  # 15
        (-50.5, 1.853, 1.7859),
        (258.833, d17, None),
        (27.025, 9.415, 1.497),
        (-22.418, 0.8, 1.84666),
        (-40.505, 1.2, None),  # 20
        (-59.684, 1.864, 1.48749),
        (-39.294, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6483648B1/example-5")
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
