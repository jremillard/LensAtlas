"""Zoom lens, 8 elements, 5.5 to 15.95 mm, f/2.79 to 3.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d17
    1: (1.089, 8.404, 5.452, 2.363, 6.292571),
    2: (5.514, 3.979, 3.557, 2.908, 7.641792),
    3: (8.193, 1.3, 0.936, 3.253, 9.918686),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.0006006, -2.5355e-05, 1.4947e-06, -1.2788e-07),
    10: (-0.2184, -0.0006237, -6.8746e-07, 1.5135e-07, 1.2164e-08),
}  # fmt: skip


def rows(d4, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (19.3574, 1.2, 1.84666),  # 1
        (14.9375, 0.349, None),
        (17.7409, 2.752, 1.6968),
        (-175.9537, d4, None),
        (-99.9969, 0.84, 1.7725),  # 5
        (4.605, 1.733, None),
        (14.5468, 1.76, 1.80518),
        (60.0003, d8, None),
        (INF, d9, None),
        (6.3631, 2.3, 1.58913),  # 10
        (-29.3771, 0.15, None),
        (12.3021, 1.27, 1.60311),
        (69.7876, 0.65, None),
        (11.6182, 0.7, 1.84666),
        (4.4105, d15, None),  # 15
        (15.0443, 2.1, 1.6968),
        (-22.9162, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6185048B1/example-4")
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
