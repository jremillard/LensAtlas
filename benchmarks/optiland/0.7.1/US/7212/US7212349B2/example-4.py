"""Zoom lens, 7 elements, 7.73 to 21.8 mm, f/2.87 to 5.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (19.1499, 6.0242, 1.00147),
    2: (8.1962, 12.6936, 1.001754),
    3: (3.3644, 20.9905, 1.002233),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.2976, -0.00015103, -1.7508e-06, -2.8264e-08, -1.407e-09),
    6: (0.0, -0.00011878, -2.4764e-06, -8.6288e-08, -1.407e-09),
    7: (34.0, 0.00014843, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (186.8129, 1.5, 1.77377),  # 1
        (6.5064, 2.5, None),
        (11.6258, 2.2, 1.80518),
        (31.2859, d4, None),
        (INF, 0.4, None),  # 5
        (9.9886, 2.2, 1.48749),
        (-31.8556, 0.1, None),
        (7.1455, 2.6, 1.6968),
        (-23.7572, 0.9, 1.720467),
        (4.724, 1.0, None),  # 10
        (51.7854, 1.3, 1.49782),
        (-42.6455, d12, None),
        (33.0418, 1.95, 1.51633),
        (-33.0418, 3.8, None),
        (INF, 2.0, 1.54437),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7212349B2/example-4")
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
