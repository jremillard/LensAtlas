"""Zoom lens, 6 elements, 25 to 50 mm, f/4.3 to 8.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (5.32, 7.06212),
    2: (3.14, 13.692077),
    3: (0.5, 29.734307),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 0.00025299, 2.11948e-06, -1.31284e-07, 1.50528e-08, 0.0),
    10: (0.0, 0.000183723, -3.42587e-06, 3.7407e-07, -1.05955e-08, 1.15579e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (10.396, 1.2, 1.581439),  # 1
        (15.838, 1.1, None),
        (-13.743, 0.9, 1.84666),
        (-27.528, 0.85, None),
        (INF, 1.35, None),  # 5
        (-35.154, 1.2, 1.58306),
        (-42.516, 0.3, None),
        (20.297, 2.7, 1.51633),
        (-10.762, d9, None),
        (-29.736, 1.8, 1.58306),  # 10
        (-23.585, 4.39, None),
        (-7.186, 1.1, 1.712995),
        (-29.269, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6384986B1/example-6")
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
