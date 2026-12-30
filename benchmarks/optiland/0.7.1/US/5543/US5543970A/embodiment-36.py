"""Zoom lens, 10 elements, 7.2 to 54.4 mm, f/1.63 to 2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20, d22
    1: (27.996, 1.5, 9.8, 6.0, 5.691737),
    2: (14.652, 14.844, 6.23, 9.57, 5.691871),
    3: (1.0, 28.496, 9.482, 6.318, 5.692298),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, 0.00030928, 3.2936e-07, 7.715e-08),
}  # fmt: skip


def rows(d5, d11, d12, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (54.945, 1.6, 1.84666),  # 1
        (31.646, 4.6, 1.58913),
        (309.521, 0.1, None),
        (30.107, 3.4, 1.691),
        (87.433, d5, None),  # 5
        (40.0, 1.0, 1.805),
        (10.237, 3.5, None),
        (-34.725, 1.0, 1.7725),
        (12.48, 1.4, None),
        (15.679, 2.7, 1.80518),  # 10
        (477.432, d11, None),
        (INF, d12, None),
        (13.035, 4.5, 1.60311),
        (131.887, 0.1, None),
        (12.897, 3.2, 1.67),  # 15
        (41.114, 0.55, None),
        (191.236, 1.4, 1.84666),
        (12.318, 1.4, None),
        (13.363, 2.3, 1.58913),
        (83.866, d20, None),  # 20
        (INF, 4.0, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-36")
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
