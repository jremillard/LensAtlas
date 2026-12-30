"""Zoom lens, 10 elements, 3.925 to 38.906 mm, f/1.65 to 2.231. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d20
    1: (0.7, 13.548, 4.742, 1.008, 1.964202),
    2: (9.346, 4.902, 1.661, 4.089, 1.966928),
    3: (11.771, 2.478, 3.978, 1.772, 2.010186),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 9.54985e-07, 2.44422e-09, -1.35287e-10, 7.01835e-13),
    11: (0.273356, 0.000167999, -2.38384e-07, -6.98826e-07, 1.68621e-08),
    12: (0.0, 0.000530255, -8.79581e-06, -2.57522e-07, 3.82254e-09),
    15: (-2.60011, 0.000164105, 8.86819e-06, 3.66126e-08, 1.63074e-09),
}  # fmt: skip


def rows(d5, d10, d12, d17, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (24.53, 1.0, 1.80518),  # 1
        (13.759, 5.0, 1.60602),
        (349.589, 0.1, None),
        (15.711, 2.8, 1.60738),
        (72.893, d5, None),  # 5
        (21.082, 0.6, 1.7725),
        (4.444, 2.3, None),
        (-5.566, 0.7, 1.66547),
        (5.566, 2.0, 1.79925),
        (INF, d10, None),  # 10
        (12.414, 1.65, 1.5145),
        (INF, d12, None),
        (-27.781, 0.6, 1.84666),
        (23.388, 2.3, 1.5145),
        (-13.163, 0.1, None),  # 15
        (16.664, 3.3, 1.48749),
        (-9.105, d17, None),
        (INF, 12.0, 1.58913),
        (INF, 3.7, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5583698A/table-23")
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
