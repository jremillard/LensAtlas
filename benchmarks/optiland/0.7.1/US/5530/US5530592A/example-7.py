"""Zoom lens, 12 elements, 1 to 10 mm, f/1.65 to 1.96. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d17, d27
    1: (0.25, 5.35, 2.49, 0.712156),
    2: (3.3, 2.3, 1.92, 1.285218),
    3: (5.33, 0.27, 2.49, 0.718202),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (9.785, 0.000882, 0.002131, -2.658e-05, 0.0002341),
}  # fmt: skip


def rows(d6, d12, d17, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (12.989, 0.285, 1.80518),  # 1
        (6.175, 0.257, None),
        (7.871, 0.803, 1.497),
        (-80.049, 0.089, None),
        (5.647, 0.857, 1.6968),  # 5
        (85.989, d6, None),
        (4.788, 0.142, 1.883),
        (1.628, 0.691, None),
        (-2.589, 0.142, 1.6968),
        (2.635, 0.178, None),  # 10
        (3.131, 0.357, 1.84666),
        (-21.153, d12, None),
        (INF, 0.267, None),
        (8.729, 0.678, 1.61293),
        (-1.896, 0.046, None),  # 15
        (-1.765, 0.142, 1.7725),
        (-12.326, d17, None),
        (-28.412, 0.464, 1.48749),
        (-4.142, 0.026, None),
        (8.004, 0.16, 1.84666),  # 20
        (2.872, 0.678, 1.48749),
        (-12.333, 0.026, None),
        (3.713, 0.535, 1.51633),
        (-11.186, 0.714, None),
        (INF, 0.446, 1.51633),  # 25
        (INF, 3.571, 1.60342),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5530592A/example-7")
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
