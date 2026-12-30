"""Zoom lens, 16 elements, 1 to 9.63 mm, f/2.88 to 3.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d18, d21, d28
    1: (0.16, 4.54, 0.38, 1.35, 0.8412434),
    2: (3.48, 1.22, 1.14, 0.58, 0.8472938),
    3: (4.41, 0.29, 0.74, 0.99, 0.8528327),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (1.21517, 0.00491283, 0.00874225, -0.0150659),
    23: (-1.13285, 0.0105455, -0.000172003, -0.0010595),
}  # fmt: skip


def rows(d5, d12, d18, d21, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (9.634, 0.25, 1.84666),  # 1
        (5.478, 0.96, 1.48749),
        (-33.876, 0.04, None),
        (4.654, 0.56, 1.696797),
        (13.134, d5, None),  # 5
        (10.939, 0.14, 1.882997),
        (1.267, 0.64, None),
        (-6.253, 0.13, 1.696797),
        (13.21, 0.09, None),
        (2.009, 0.5, 1.84666),  # 10
        (-14.0, 0.13, 1.834),
        (2.797, d12, None),
        (INF, 0.48, None),
        (5.174, 0.36, 1.696797),
        (-3.972, 0.13, None),  # 15
        (4.479, 0.39, 1.583126),
        (-1.974, 0.11, 1.84666),
        (-6.598, d18, None),
        (-2.69, 0.34, 1.761821),
        (-1.423, 0.13, 1.603112),  # 20
        (3.664, d21, None),
        (4.531, 0.52, 1.58313),
        (-2.178, 0.04, None),
        (4.759, 0.45, 1.603112),
        (-2.921, 0.11, 1.84666),  # 25
        (7.722, 0.54, None),
        (INF, 0.54, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6392816B1/example-2")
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
