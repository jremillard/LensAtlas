"""Zoom lens, 7 elements, 36.1 to 101.9 mm, f/4.1 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (18.419, 12.797, 13.0481),
    2: (12.319, 5.82, 36.653578),
    3: (2.9, 3.1, 66.323702),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -9.9523e-06, 7.228e-07, -2.879e-08, 5.713e-10, -4.1301e-12),
    6: (0.0, 5.0891e-05, 5.9506e-07, -2.6495e-08, 6.6471e-10, -5.8689e-12),
    12: (0.0, 3.8417e-05, -3.4333e-07, 1.2401e-08, -1.5738e-10, 8.3719e-13),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (122.843, 1.1, 1.72),  # 1
        (16.636, 1.85, None),
        (18.328, 4.0, 1.70055),
        (42.144, d4, None),
        (14.075, 4.5, 1.60311),  # 5
        (-2575.261, 0.5, None),
        (-79.004, 4.0, 1.84666),
        (18.259, 1.3, None),
        (33.82, 3.65, 1.66446),
        (-19.939, 1.5, None),  # 10
        (INF, d11, None),
        (-61.107, 3.75, 1.5834),
        (-17.994, 2.6, None),
        (-12.421, 1.0, 1.7725),
        (-175.424, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5539582A/table-8")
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
