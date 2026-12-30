"""Vari-focal lens, 7 elements, 7 to 21 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.35  # no value depends on it

POSITIONS = {  # d5, d7, d10, d13
    1: (32.632, 0.6, 0.8, 17.15723),
    2: (16.134, 11.893, 6.004, 17.15784),
    3: (4.507, 12.94, 16.584, 17.15797),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 4.9237e-05, 5.1699e-07),
}  # fmt: skip


def rows(d5, d7, d10, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (14.3307, 1.0, 1.7725),  # 1
        (9.2878, 3.4, None),
        (22.3754, 3.6, 1.80518),
        (182.6498, 1.0, 1.7725),
        (9.6921, d5, None),  # 5
        (31.1842, 2.8, 1.60311),
        (-94.2051, d7, None),
        (32.2391, 1.0, 1.80518),
        (12.4066, 5.8, 1.6968),
        (-21.7625, d10, None),  # 10
        (INF, 3.0, None),
        (-5.9364, 1.6, 1.49216),
        (-6.8832, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5157550A/embodiment-25")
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
