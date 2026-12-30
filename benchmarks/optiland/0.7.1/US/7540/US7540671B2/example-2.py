"""Zoom lens, 5 elements, 5.5 to 10.9 mm, f/2.8 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.28  # no value depends on it

POSITIONS = {  # d7, d11, d13
    1: (1.71, 0.49, 0.71569),
    2: (0.76, 3.03, 0.73465),
    3: (0.1, 6.62, 0.660737),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.028439, 0.00911709, 0.00700659, 0.0),
    3: (-0.894, -0.00681547, 0.00563263, 0.00581608, 0.0),
    7: (-0.359, -0.00465568, -0.00156716, 0.000186252, -7.145e-05),
    10: (-4.566, -0.0278392, 0.00486515, -0.000540423, 0.0),
}  # fmt: skip


def rows(d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (INF, 0.55, None),  # 1
        (-2.158, 0.69, 1.497),
        (-2.071, 0.1, None),
        (10.989, 0.6, 1.84666),
        (4.313, 0.12, None),  # 5
        (4.932, 1.16, 1.51633),
        (-2.401, d7, None),
        (-6.483, 0.62, 1.84666),
        (-3.958, 0.79, None),
        (-2.597, 0.6, 1.8061),  # 10
        (61.065, d11, None),
        (INF, 0.5, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7540671B2/example-2")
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
