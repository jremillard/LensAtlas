"""Zoom lens, 7 elements, 40.2 to 116.4 mm, f/4.1 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d5, d12, d16
    1: (14.973, 6.686, 14.637, 13.867504),
    2: (7.835, 6.686, 6.485, 40.88775),
    3: (2.4, 0.686, 3.35, 74.981982),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.1865e-05, 7.0485e-07, -2.3732e-08, 3.4975e-10, -1.8569e-12),
    7: (0.0, 3.0289e-05, 5.4341e-07, -2.1916e-08, 3.9067e-10, -2.4155e-12),
    13: (0.0, 3.8286e-05, -3.2483e-07, 1.0535e-08, -1.1131e-10, 5.0736e-13),
}  # fmt: skip


def rows(d4, d5, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (121.418, 1.226, 1.72),  # 1
        (18.55, 2.061, None),
        (20.192, 4.457, 1.68893),
        (46.835, d4, None),
        (INF, d5, None),  # 5
        (15.757, 5.014, 1.60311),
        (-1556.274, 0.557, None),
        (-92.764, 4.457, 1.84666),
        (20.204, 1.449, None),
        (36.884, 4.067, 1.66446),  # 10
        (-23.216, 1.839, None),
        (INF, d12, None),
        (-68.221, 4.179, 1.5834),
        (-19.576, 2.73, None),
        (-12.696, 1.114, 1.72),  # 15
        (-173.269, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5539582A/table-9")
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
