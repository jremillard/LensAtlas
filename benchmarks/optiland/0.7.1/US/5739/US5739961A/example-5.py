"""Zoom lens, 11 elements, 1 to 12.32 mm, f/1.85 to 2.36. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d17, d24
    1: (0.18, 4.79, 1.86, 0.9757529),
    2: (3.51, 0.55, 0.98, 2.753455),
    3: (4.94, 0.32, 1.46, 1.082025),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (9.8e-09, -0.00334036, 0.000157821, 0.000156948, 2.20559e-05),
}  # fmt: skip


def rows(d6, d12, d17, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (13.874, 0.27, 1.84666),  # 1
        (6.076, 0.34, None),
        (10.228, 0.82, 1.6968),
        (-111.251, 0.05, None),
        (5.021, 1.04, 1.6968),  # 5
        (106.013, d6, None),
        (19.187, 0.18, 1.7725),
        (1.428, 0.67, None),
        (-3.407, 0.16, 1.6968),
        (2.528, 0.23, None),  # 10
        (2.928, 0.54, 1.84666),
        (39.425, d12, None),
        (INF, 0.34, None),
        (7.108, 0.79, 1.58313),
        (-2.671, 0.05, None),  # 15
        (-2.281, 0.23, 1.60342),
        (-3.766, d17, None),
        (4.943, 0.18, 1.84666),
        (2.241, 0.77, 1.51633),
        (-4.945, 0.23, None),  # 20
        (52.382, 0.43, 1.51633),
        (-6.768, 1.13, None),
        (INF, 1.13, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5739961A/example-5")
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
