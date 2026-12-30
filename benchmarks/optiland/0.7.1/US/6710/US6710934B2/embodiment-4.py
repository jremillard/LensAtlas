"""Zoom lens, 7 elements, 5.91 to 17.06 mm, f/2.8 to 4.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (16.61, 4.974, 2.675, 1.706369),
    2: (5.8, 11.509, 2.784, 1.702197),
    3: (2.5, 17.6734, 2.675, 1.696432),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.559111, -1.66786e-05, -3.51578e-07, -3.18581e-08, -7.83358e-10),
    6: (-3.569515, -0.000240665, -3.60723e-05, -1.31973e-06, 3.28949e-08),
    7: (0.617655, -3.91816e-05, -1.18013e-05, -1.7914e-06, 1.10012e-07),
    12: (-23.070513, -0.000767529, 2.83532e-05, -5.00196e-07, -2.80553e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (81.976, 1.3, 1.806),  # 1
        (5.26, 1.53, None),
        (8.493, 2.08, 1.847),
        (22.756, d4, None),
        (INF, 0.65, None),  # 5
        (8.232, 2.63, 1.515),
        (-12.408, 0.14, None),
        (12.68, 1.91, 1.804),
        (-5.543, 0.6, 1.648),
        (4.56, d10, None),  # 10
        (50.1, 1.77, 1.515),
        (-14.253, d12, None),
        (INF, 2.35, 1.517),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710934B2/embodiment-4")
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
