"""Zoom lens, 9 elements, 1 to 9.5 mm, f/1.6 to 2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d17, d19
    1: (0.15, 3.65, 1.34, 1.42, 0.2546976),
    2: (2.28, 1.52, 0.68, 2.07, 0.2556629),
    3: (3.53, 0.26, 1.34, 1.42, 0.2516669),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (1.9535, -0.023095, -0.00306, -0.0019363, 0.00045636),
    17: (-4.7076, -0.0058418, -0.0020602, -0.0053147, -0.00046424),
}  # fmt: skip


def rows(d5, d11, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (10.0709, 0.1887, 1.80518),  # 1
        (4.6092, 1.1132, 1.60311),
        (-27.1166, 0.0377, None),
        (3.5795, 0.5849, 1.6935),
        (7.691, d5, None),  # 5
        (5.0452, 0.0943, 1.883),
        (1.2947, 0.5821, None),
        (-2.1578, 0.0943, 1.6968),
        (2.0488, 0.2075, None),
        (2.7487, 0.3396, 1.84666),  # 10
        (-27.2922, d11, None),
        (INF, 0.2075, None),
        (2.8884, 0.5849, 1.58313),
        (-7.7802, d14, None),
        (3.1726, 0.0943, 1.84666),  # 15
        (1.3771, 0.7925, 1.58313),
        (-3.4779, d17, None),
        (INF, 1.0, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638216A/example-21")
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
