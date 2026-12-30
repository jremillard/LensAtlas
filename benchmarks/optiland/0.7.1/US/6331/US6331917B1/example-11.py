"""Zoom lens, 9 elements, 5.504 to 15.856 mm, f/1.99 to 2.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d9, d10, d15, d17
    1: (0.7566, 8.7125, 4.9718, 2.2537, 5.468131),
    2: (5.0506, 4.4098, 3.2094, 3.0666, 6.417372),
    3: (8.197, 1.3, 0.936, 3.9604, 7.79278),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.00026558, 4.2392e-06, -5.4464e-07, 1.2756e-08),
    11: (-0.2184, -0.00018121, -1.3295e-06, 1.4549e-07, -4.6461e-09),
    16: (0.0, -0.00025114, 3.1103e-06, -1.1345e-08, 0.0),
}  # fmt: skip


def rows(d4, d9, d10, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (18.2001, 1.173, 1.80518),  # 1
        (13.0296, 0.3357, None),
        (13.9728, 4.847, 1.6968),
        (3102.7527, d4, None),
        (424.607, 0.8, 1.7725),  # 5
        (5.6105, 2.9586, None),
        (-105.0017, 0.8, 1.48749),
        (10.6618, 2.3225, 1.7225),
        (74.1193, d9, None),
        (INF, d10, None),  # 10
        (9.2181, 2.9948, 1.6691),
        (-30.4447, 0.1424, None),
        (7.5345, 2.5546, 1.6779),
        (80.3022, 0.7, 1.84666),
        (4.9693, d15, None),  # 15
        (9.4973, 2.8365, 1.6691),
        (-38.4689, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6331917B1/example-11")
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
