"""Zoom lens, 10 elements, 1 to 10 mm, f/1.85 to 2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20
    1: (0.18, 2.55, 1.37, 0.822956),
    2: (1.68, 1.05, 0.5, 1.693929),
    3: (2.61, 0.12, 1.37, 0.798553),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.07573, 0.00325487, -0.00522703, 0.00894018, -0.00470196),
    16: (-1.25939, 0.0201409, -0.0652327, 0.191489, -0.16652),
}  # fmt: skip


def rows(d5, d10, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (10.578, 0.17, 1.92307),  # 1
        (3.776, 1.07, 1.701536),
        (-22.567, 0.04, None),
        (3.385, 0.6, 1.799516),
        (11.032, d5, None),  # 5
        (11.147, 0.12, 1.882997),
        (0.982, 0.47, None),
        (-1.352, 0.12, 1.651597),
        (1.408, 0.46, 1.846659),
        (-14.917, d10, None),  # 10
        (1.363, 0.61, 1.6691),
        (-14.111, 0.17, None),
        (INF, 0.2, None),
        (1.623, 0.12, 1.922862),
        (1.024, d15, None),  # 15
        (1.723, 0.61, 1.583126),
        (-1.646, 0.12, 1.846659),
        (-3.976, 0.18, None),
        (INF, 0.85, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5933283A/example-3")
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
