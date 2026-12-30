"""Zoom projection lens, 15 elements, 15.91 to 30.85 mm, f/2.29 to 3.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d13, d25, d29
    1: (1.04, 25.75, 34.0, 0.5017895),
    2: (5.01, 9.34, 46.43, 0.5122575),
    3: (1.05, 1.07, 58.67, 0.5066524),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-106.452, 6.15109e-05, -2.48455e-07, 1.98935e-09, -9.76306e-12, 2.6656e-14),
    20: (-35.3725, 2.63925e-05, 1.93794e-08, -7.54587e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d13, d25, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (195.796, 2.5, 1.5168),  # 1
        (-297.598, d2, None),
        (82.228, 2.0, 1.8047),
        (14.6, 4.91, None),
        (-46.694, 1.8, 1.8042),  # 5
        (22.716, 5.15, 1.69895),
        (-31.102, 2.71, None),
        (-13.082, 4.48, 1.8042),
        (-29.546, 0.2, None),
        (162.756, 4.11, 1.7433),  # 10
        (-25.9, 0.72, None),
        (-21.175, 2.0, 1.51823),
        (-67.454, d13, None),
        (25.745, 5.7, 1.497),
        (-93.495, 0.2, None),  # 15
        (40.174, 3.03, 1.497),
        (135.625, 7.31, None),
        (-29.388, 1.0, 1.8042),
        (23.426, 4.61, 1.60602),
        (-117.124, 0.2, None),  # 20
        (42.562, 5.76, 1.58913),
        (-28.377, 0.2, None),
        (-104.552, 1.2, 1.8042),
        (21.855, 8.5, 1.48749),
        (-27.426, d25, None),  # 25
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.63, None),
        (INF, 3.0, 1.48745),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7394599B2/table-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
