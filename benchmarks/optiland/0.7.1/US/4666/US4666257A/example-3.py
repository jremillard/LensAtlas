"""Zoom lens, 15 elements, 36.2 to 101.9 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d23, d28
    1: (1.55, 19.56, 1.56, 37.56728),
    2: (13.57, 7.55, 10.5, 37.56715),
    3: (19.7, 1.41, 15.42, 37.59912),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    22: (0.0, 0.00073, -1.264e-05, 2.647e-08, -1.45e-10, -2.23e-12),
}  # fmt: skip


def rows(d5, d13, d23, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (154.01, 2.3, 1.80518),  # 1
        (58.98, 7.51, 1.6516),
        (-168.16, 0.12, None),
        (31.86, 3.52, 1.58913),
        (54.68, d5, None),  # 5
        (98.12, 1.2, 1.8061),
        (15.33, 5.23, None),
        (-38.16, 1.2, 1.883),
        (105.06, 0.14, None),
        (32.42, 4.38, 1.80518),  # 10
        (-33.12, 0.98, None),
        (-22.19, 1.2, 1.7725),
        (-84.08, d13, None),
        (INF, 1.0, None),
        (55.83, 2.3, 1.6516),  # 15
        (-208.99, 0.1, None),
        (35.59, 2.69, 1.6968),
        (140.96, 0.1, None),
        (21.9, 6.84, 1.51742),
        (-156.53, 4.8, 1.84666),  # 20
        (17.5, 2.96, None),
        (45.3, 3.06, 1.59551),
        (-36.58, d23, None),
        (23.0, 1.44, 1.59551),
        (25.66, 2.07, None),  # 25
        (-215.07, 1.32, 1.804),
        (31.74, 2.7, 1.61293),
        (189.56, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4666257A/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
