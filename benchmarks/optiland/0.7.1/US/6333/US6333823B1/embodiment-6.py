"""Zoom lens for a digital camera, 9 elements, 8.42 to 23.8 mm, f/2.8 to 5.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.42  # no value depends on it

POSITIONS = {  # d2, d8, d9, d16, d20
    1: (2.0, 19.637, 11.043, 6.693, -0.0023),
    2: (9.868, 11.769, 3.483, 14.253, -0.005),
    3: (9.375, 12.262, 0.692, 17.043, -0.0049),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -0.0007326, -7.913e-06, -3.993e-07),
}  # fmt: skip


def rows(d2, d8, d9, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (22.136, 5.696, 1.48749),  # 1
        (110.594, d2, None),
        (21.5, 1.4, 1.834),
        (7.105, 4.474, None),
        (-90.229, 1.3, 1.7725),  # 5
        (14.565, 0.144, None),
        (11.145, 3.2, 1.80518),
        (38.776, d8, None),
        (INF, d9, None),
        (8.246, 2.93, 1.497),  # 10
        (88.917, 0.1, None),
        (9.951, 2.634, 1.48749),
        (-229.365, 1.2, 1.84666),
        (27.591, 1.31, None),
        (22.139, 1.3, 1.6691),  # 15
        (10.08, d16, None),
        (-24.082, 2.0, 1.6727),
        (-16.4, 5.0, None),
        (INF, 3.79, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6333823B1/embodiment-6")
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
