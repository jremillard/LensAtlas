"""Zoom lens, 10 elements, 1 to 3.762 mm, f/2.55 to 5.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d17, d21
    1: (3.09912, 0.35434, 0.242594),
    2: (1.22825, 1.31913, 0.242905),
    3: (0.26699, 3.18403, 0.243879),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.043007, -0.0114119, -0.0187353, 0.0245463),
    19: (0.0, 0.120353, -0.162829, 0.458834, -0.558854),
}  # fmt: skip


def rows(d6, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (3.1105, 0.1578, 1.804),  # 1
        (1.1962, 0.4368, None),
        (-5.2567, 0.1335, 1.53996),
        (3.0142, 0.0412, None),
        (1.886, 0.2762, 1.84666),  # 5
        (4.4021, d6, None),
        (INF, 0.2184, None),
        (1.4413, 0.3922, 1.7433),
        (-2.0224, 0.1092, 1.80518),
        (-4.547, 0.0243, None),  # 10
        (1.4603, 0.3053, 1.56384),
        (-4.9732, 0.2849, 1.801),
        (0.8323, 0.0754, None),
        (1.3632, 0.1823, 1.801),
        (1.1079, 0.4478, None),  # 15
        (1.6548, 0.2256, 1.717),
        (4.3291, d17, None),
        (8.5232, 0.2427, 1.58313),
        (-2.816, 0.1214, None),
        (INF, 0.4, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6498688B2/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
