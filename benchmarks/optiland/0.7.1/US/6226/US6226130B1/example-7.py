"""Zoom lens, 12 elements, 1 to 16.1 mm, f/1.65 to 2.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d18, d29
    1: (0.17, 7.05, 4.07, 0.4552271),
    2: (5.42, 1.81, 3.07, 1.444372),
    3: (6.9, 0.33, 4.11, 0.4216038),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (22.3235, -0.0058258, -0.000105814, -1.52391e-05),
    19: (0.755412, -0.0035632, 1.14992e-05, -1.20454e-05),
}  # fmt: skip


def rows(d5, d13, d18, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (13.567, 0.3, 1.84666),  # 1
        (7.118, 1.01, 1.603112),
        (-125.995, 0.01, None),
        (6.654, 0.58, 1.696797),
        (18.01, d5, None),  # 5
        (8.678, 0.16, 1.882997),
        (1.526, 0.64, None),
        (-5.907, 0.14, 1.834807),
        (7.868, 0.11, None),
        (3.102, 0.55, 1.84666),  # 10
        (-6.652, 0.04, None),
        (-4.703, 0.14, 1.772499),
        (13.795, d13, None),
        (INF, 0.65, None),
        (-3.705, 0.18, 1.772499),  # 15
        (-16.327, 0.35, None),
        (11.96, 0.81, 1.583126),
        (-3.626, d18, None),
        (5.02, 0.64, 1.583126),
        (-54.719, 0.3, None),  # 20
        (10.668, 0.18, 1.84666),
        (3.837, 0.81, 1.48749),
        (-5.488, 0.35, None),
        (INF, 0.35, 1.51633),
        (INF, 0.71, None),  # 25
        (INF, 0.24, 1.55),
        (INF, 3.54, 1.58913),
        (INF, 0.42, 1.52),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6226130B1/example-7")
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
