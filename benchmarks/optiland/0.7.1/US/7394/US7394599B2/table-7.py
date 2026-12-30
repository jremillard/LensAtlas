"""Zoom projection lens, 13 elements, 15.91 to 30.85 mm, f/2.29 to 3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d9, d21, d25
    1: (1.04, 25.4, 34.0, 0.4949159),
    2: (4.95, 9.19, 46.3, 0.4846634),
    3: (1.04, 1.07, 58.32, 0.4714431),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-4.49852, 4.5561e-05, -5.90755e-08, 9.8661e-10, -6.47252e-12, 2.53858e-14),
    9: (0.0, -7.62091e-06, -1.49971e-08, 3.40757e-11, -2.43114e-13, 0.0),
    16: (110.025, 3.28995e-05, 1.57008e-08, -1.83013e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d9, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (172.425, 2.5, 1.5168),  # 1
        (-400.0, d2, None),
        (30.356, 2.0, 1.8042),
        (11.614, 6.22, None),
        (-29.103, 4.01, 1.717),  # 5
        (90.272, 7.16, 1.84666),
        (-25.517, 1.3, None),
        (-14.375, 8.41, 1.80486),
        (-29.753, d9, None),
        (27.399, 4.92, 1.497),  # 10
        (-208.679, 0.2, None),
        (44.904, 3.43, 1.497),
        (-399.439, 7.21, None),
        (-32.961, 1.0, 1.8042),
        (26.732, 4.06, 1.57135),  # 15
        (-175.346, 0.2, None),
        (37.737, 6.06, 1.48749),
        (-27.03, 0.2, None),
        (-399.943, 1.2, 1.8042),
        (22.482, 8.67, 1.48749),  # 20
        (-29.72, d21, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.63, None),
        (INF, 3.0, 1.48745),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7394599B2/table-7")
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
