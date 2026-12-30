"""Zoom lens, 9 elements, 4.452 to 12.92 mm, f/2.82 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (21.86, 1.0, 0.73),
    2: (10.93, 1.28, 3.21),
    3: (1.7, 5.88, 7.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.52, -0.00017115, -9.18982e-07, -1.90211e-10, -2.10007e-10),
    8: (0.0, -6.24211e-05, -1.75655e-07, -3.26422e-08, 1.13753e-09),
    17: (0.0, -0.000731548, 2.8503e-07, 2.75107e-13, 2.53692e-16),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (170.13, 1.0, 1.72916),  # 1
        (23.771, 1.25, None),
        (48.101, 1.0, 1.7859),
        (6.85, 3.0, None),
        (15.108, 2.39, 1.84666),  # 5
        (75.289, d6, None),
        (INF, 1.5, None),
        (22.807, 1.43, 1.7725),
        (-38.276, 0.1, None),
        (6.259, 3.21, 1.7859),  # 10
        (101748.729, 0.7, 1.84666),
        (4.406, 1.67, None),
        (-244.579, 1.24, 1.48749),
        (-21.974, d14, None),
        (25.0, 1.31, 1.48749),  # 15
        (-200.0, d16, None),
        (-472.65, 2.56, 1.48749),
        (-8.225, 1.0, None),
        (INF, 0.8, 1.51633),
        (INF, 1.44, 1.54771),  # 20
        (INF, 0.5, None),
        (INF, 0.7, 1.51633),
        (INF, 1.2, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6862408B2/example-3")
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
