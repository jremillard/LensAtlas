"""Zoom lens, 6 elements, 25 to 60 mm, f/4.65 to 8.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d10, d12
    1: (10.8056, 0.6, 14.9198, 6.493867),
    2: (9.1777, 1.8568, 9.954, 21.798917),
    3: (2.9757, 2.6053, 9.0618, 35.80363),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 1.6801e-05, -6.5833e-09, 1.3631e-09, -7.5952e-12),
    5: (0.0, -9.7765e-05, -1.4091e-07, -1.8522e-08, 3.1154e-10),
    11: (0.0, -4.395e-05, -2.5247e-06, 6.9385e-08, -7.4871e-10),
}  # fmt: skip


def rows(d2, d6, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-61.6724, 1.32, 1.72916),  # 1
        (48.3801, d2, None),
        (17.5798, 2.013, 1.60342),
        (-234.3015, 1.053, None),
        (-151.0186, 1.25, 1.76182),  # 5
        (17.6159, d6, None),
        (10.0707, 1.2, 1.72342),
        (6.4989, 4.0, 1.53172),
        (-15.2278, 0.8, None),
        (INF, d10, None),  # 10
        (-9.1574, 1.8, 1.72916),
        (-30.4726, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793532A/example-7")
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
