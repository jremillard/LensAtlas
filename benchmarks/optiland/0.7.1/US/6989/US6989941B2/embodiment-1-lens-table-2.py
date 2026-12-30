"""Zoom lens, 8 elements, 2.95 to 7.95 mm, f/0.96 to 1.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.15  # no value depends on it

POSITIONS = {  # d7, d8, d16, d18
    1: (11.93, 8.0, 1.0, 4.06531),
    2: (1.84, 0.71, 8.3, 4.061496),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    9: (-0.1563706, 0.0004728209, -0.0007156535, 0.0001447493, -8.318544e-06, -1.591019e-06, -6.372899e-08, 5.90886e-08, -4.137393e-09),
    10: (1.143404, 0.0005749652, -0.0002671578, 0.000124133, 1.22451e-05, -8.496123e-06, 1.101385e-06, -3.958868e-08, -6.643363e-10),
}  # fmt: skip


def rows(d7, d8, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (24.71, 0.8, 1.816),  # 1
        (8.753, 0.681, None),
        (11.201, 0.7, 1.804),
        (6.077, 3.59, None),
        (-11.687, 1.903, 1.62004),  # 5
        (10.444, 2.565, 1.84666),
        (-60.21, d7, None),
        (INF, d8, None),
        (9.003, 5.857, 1.497),
        (-16.549, 0.1, None),  # 10
        (21.845, 2.711, 1.58913),
        (-76.561, 0.1, None),
        (66.787, 0.8, 1.84666),
        (8.383, 0.882, None),
        (12.603, 3.677, 1.62041),  # 15
        (-18.091, d16, None),
        (INF, 4.0, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6989941B2/embodiment-1-lens-table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
