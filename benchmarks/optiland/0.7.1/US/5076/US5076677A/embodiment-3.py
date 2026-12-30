"""Zoom lens, 8 elements, 28.8 to 68 mm, f/3.6 to 4.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d17
    1: (37.0103, -0.4788, 44.5985),
    2: (11.504, 7.8712, 54.3861),
    3: (2.3319, 11.2712, 66.3859),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.484e-05, 2.129e-08, -2.238e-11, 1.89e-13),
}  # fmt: skip


def rows(d6, d16, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (155.838, 1.8, 1.77279),  # 1
        (19.821, 4.9, None),
        (38.781, 2.0, 1.50137),
        (22.728, 4.4, None),
        (30.993, 5.4, 1.68893),  # 5
        (123.147, d6, None),
        (INF, 1.0, None),
        (45.667, 4.0, 1.6968),
        (-401.126, 0.1, None),
        (34.989, 3.0, 1.49782),  # 10
        (89.594, 0.1, None),
        (23.343, 6.0, 1.5186),
        (-63.582, 7.15, 1.90265),
        (19.33, 2.0, None),
        (-3775.827, 3.0, 1.6172),  # 15
        (-28.059, d16, None),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5076677A/embodiment-3")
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
