"""Zoom lens, 11 elements, 1 to 9.76 mm, f/1.85 to 2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d17, d22
    1: (0.15, 2.74, 1.64, 0.190761),
    2: (2.13, 0.75, 0.81, 1.020071),
    3: (2.69, 0.19, 1.63, 0.198947),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-3.24, 0.06578, -0.01729, -0.0008774, 0.001601),
    15: (0.1204, -0.002688, 0.01003, -0.02891, 0.0),
    18: (-3.069, 0.02134, -0.004773, 0.01123, -0.004209),
}  # fmt: skip


def rows(d5, d10, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (13.534, 0.18, 1.84666),  # 1
        (4.112, 1.21, 1.71299),
        (-16.831, 0.04, None),
        (3.173, 0.6, 1.77249),
        (6.78, d5, None),  # 5
        (4.37, 0.14, 1.8348),
        (1.013, 0.57, None),
        (-1.234, 0.12, 1.69679),
        (1.525, 0.44, 1.84666),
        (-11.259, d10, None),  # 10
        (INF, 0.33, None),
        (1.649, 0.76, 1.6779),
        (-13.084, 0.04, None),
        (2.28, 0.14, 1.84666),
        (1.243, 0.18, None),  # 15
        (2.016, 0.4, 1.58312),
        (4.117, d17, None),
        (2.391, 0.64, 1.58913),
        (-1.763, 0.12, 1.84666),
        (-3.732, 0.6, None),  # 20
        (INF, 0.88, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6473231B2/example-3")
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
