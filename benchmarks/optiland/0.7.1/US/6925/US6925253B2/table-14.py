"""Zoom lens for a digital still camera, 5.12-15.36 mm, f/2.72-4.81, table 14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (18.499, 3.411, 1.808, 1.926262),
    2: (7.977, 8.059, 1.808, 1.91816),
    3: (1.893, 16.078, 1.808, 1.934112),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.465564, -0.000351504, -5.53578e-06, 7.4415e-08, -7.19935e-09),
    8: (-0.0637138, -0.000145258, -2.69365e-06, 1.33203e-07, -6.58408e-09),
    14: (0.0, 0.000749376, 1.30216e-05, 2.17091e-06, -7.28146e-08),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (15.215, 1.024, 1.7725),  # 1
        (5.875, 2.195, None),
        (39.59, 1.05, 1.60602),
        (8.509, 2.423, None),
        (13.275, 1.92, 1.74077),  # 5
        (56.498, d6, None),
        (INF, 0.896, None),
        (7.399, 2.176, 1.60602),
        (INF, 1.168, None),
        (11.355, 1.92, 1.6968),  # 10
        (-89.845, 0.896, 1.80518),
        (6.983, 0.479, None),
        (19.623, 2.048, 1.60602),
        (1279.999, d14, None),
        (33.561, 1.536, 1.5168),  # 15
        (-33.561, d16, None),
        (INF, 3.37, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6925253B2/table-14")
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
