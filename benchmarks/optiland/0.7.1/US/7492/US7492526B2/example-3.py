"""Zoom lens, 11 elements, 6.455 to 73 mm, f/2.8 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d11, d20, d22, d26
    1: (1.23769, 21.67699, 3.6186, 4.00252, 2.861962),
    2: (27.99785, 5.70034, 8.28437, 7.21263, 2.861765),
    3: (32.49664, 1.00001, 21.43279, 2.29346, 2.861433),
}

ASPHERES = {  # surface: K, A6, A8
    7: (-0.2675, -1.1162e-06, 1.2989e-08),
    13: (-2.3857, -8.1245e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d20, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (116.7912, 1.3, 1.90366),  # 1
        (40.1792, 4.3, 1.49782),
        (-124.5626, 0.1, None),
        (35.9872, 3.4, 1.748099),
        (218.7908, d5, None),  # 5
        (-403.5813, 1.0, 1.90265),
        (6.6834, 2.7, None),
        (-13.7593, 1.0, 1.90366),
        (-53.1667, 0.2, None),
        (24.0328, 2.0, 1.94595),  # 10
        (-42.1387, d11, None),
        (INF, 0.5, None),
        (15.0414, 2.0, 1.58313),
        (-1734.2537, 0.1, None),
        (7.5312, 2.4, 1.49782),  # 15
        (-57.0133, 2.6, None),
        (-35.4875, 1.0, 2.00069),
        (7.1794, 1.0, None),
        (22.4575, 2.0, 1.85026),
        (-21.1426, d20, None),  # 20
        (12.5185, 1.7, 1.49782),
        (49.5554, d22, None),
        (INF, 1.65, 1.51633),
        (INF, 0.4, None),
        (INF, 0.5, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7492526B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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
