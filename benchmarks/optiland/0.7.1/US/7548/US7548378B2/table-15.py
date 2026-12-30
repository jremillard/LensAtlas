"""Zoom projection lens, 17 elements, 15.93 to 30.84 mm, f/2.29 to 3.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d11, d15, d29, d33
    1: (1.19, 7.16, 22.88, 34.0, 0.4751248),
    2: (6.6, 4.43, 10.84, 43.36, 0.4696663),
    3: (4.08, 2.71, 0.79, 57.65, 0.4472009),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-5.26706, 3.92529e-05, -1.06928e-07, 1.2192e-09, -7.41996e-12, 2.42702e-14),
}  # fmt: skip


def rows(d2, d11, d15, d29, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (147.478, 2.2, 1.5168),  # 1
        (-451.898, d2, None),
        (71.46, 2.0, 1.80139),
        (13.214, 7.54, None),
        (-21.596, 1.0, 1.834),  # 5
        (186.207, 4.0, 1.72825),
        (-17.989, 1.23, None),
        (-13.088, 1.4, 1.8045),
        (-31.424, 0.2, None),
        (-349.709, 2.47, 1.69895),  # 10
        (-36.638, d11, None),
        (-23.72, 1.4, 1.51742),
        (-27.149, 0.2, None),
        (321.072, 2.13, 1.48749),
        (-72.689, d15, None),  # 15
        (403.587, 3.59, 1.5924),
        (-39.72, 0.2, None),
        (34.188, 5.79, 1.497),
        (-28.551, 1.4, 1.7725),
        (-106.549, 3.63, None),  # 20
        (-38.152, 1.4, 1.713),
        (-99.175, 10.04, None),
        (-125.257, 2.93, 1.6727),
        (-31.916, 0.2, None),
        (110.804, 1.4, 2.0816),  # 25
        (20.444, 5.3, 1.48749),
        (-83.213, 0.2, None),
        (74.782, 2.24, 1.7859),
        (-494.398, d29, None),
        (-100.0, 3.0, 1.7725),  # 30
        (-44.0, 0.66, None),
        (INF, 3.0, 1.48745),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7548378B2/table-15")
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
