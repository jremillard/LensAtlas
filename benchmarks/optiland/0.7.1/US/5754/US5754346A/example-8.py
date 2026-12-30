"""Zoom lens, 10 elements, 1 to 7.76 mm, f/1.85 to 2.18. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d15, d22
    1: (0.17, 3.67, 1.61, 0.881183),
    2: (2.44, 0.73, 0.93, 2.222706),
    3: (3.41, 0.34, 0.98, 1.594437),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (8.70217e-09, -0.0101525, -0.000601863, -3.79022e-05, -6.64041e-06),
}  # fmt: skip


def rows(d6, d12, d15, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (11.653, 0.26, 1.84666),  # 1
        (5.012, 0.29, None),
        (8.979, 0.65, 1.6968),
        (-42.221, 0.04, None),
        (3.99, 0.7, 1.6968),  # 5
        (76.537, d6, None),
        (12.126, 0.17, 1.7725),
        (1.393, 0.47, None),
        (-2.895, 0.15, 1.72),
        (1.78, 0.22, None),  # 10
        (2.323, 0.52, 1.84666),
        (17.726, d12, None),
        (INF, 0.32, None),
        (5.632, 0.76, 1.58313),
        (-4.605, d15, None),  # 15
        (4.658, 0.17, 1.84666),
        (1.971, 0.73, 1.51633),
        (-4.748, 0.22, None),
        (-188.79, 0.41, 1.48749),
        (-3.969, 1.08, None),  # 20
        (INF, 1.08, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5754346A/example-8")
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
