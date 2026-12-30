"""Zoom lens, 9 elements, 1 to 3 mm, f/2.5 to 4.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d14, d19
    1: (3.03, 0.4, 0.88, -0.008284381),
    2: (1.43, 1.87, 0.56, -0.005686161),
    3: (0.34, 3.62, 0.34, -0.009247166),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.0400774, -0.00632914, -0.00821616, 0.000642064),
    8: (0.0, -0.0645705, -0.0192709, -0.110326, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (7.022, 0.22, 1.7432),  # 1
        (1.616, 0.14, None),
        (2.913, 0.15, 1.7725),
        (1.304, 0.33, None),
        (1.814, 0.43, 1.84666),  # 5
        (4.242, d6, None),
        (INF, 0.15, None),
        (0.926, 0.4, 1.8061),
        (5.825, 0.15, 1.84666),
        (0.83, 0.31, None),  # 10
        (4.641, 0.28, 1.72916),
        (-2.815, d12, None),
        (3.532, 0.31, 1.6968),
        (-32.824, d14, None),
        (INF, 0.27, 1.54771),  # 15
        (INF, 0.15, None),
        (INF, 0.15, 1.51633),
        (INF, 0.19, None),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6744564B2/example-1")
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
