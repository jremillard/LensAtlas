"""Zoom lens, 10 elements, 1 to 3.762 mm, f/2.64 to 5.34. Optiland 0.7.1.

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
    1: (3.07158, 0.32105, 0.349977),
    2: (1.22258, 1.27394, 0.350154),
    3: (0.2707, 3.11948, 0.350759),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.04793, -0.0241273, 0.0483277, -0.0661716),
    19: (-58.8817, -0.0860311, 0.278699, -0.251478, 0.0),
}  # fmt: skip


def rows(d6, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (3.0112, 0.1578, 1.804),  # 1
        (1.178, 0.4126, None),
        (-6.1499, 0.1335, 1.804),
        (3.1539, 0.0485, None),
        (2.052, 0.2791, 1.84666),  # 5
        (11.35, d6, None),
        (INF, 0.2184, None),
        (1.3621, 0.4612, 1.66547),
        (-1.3047, 0.1092, 1.834),
        (-2.9325, 0.0243, None),  # 10
        (1.178, 0.2913, 1.6516),
        (-11.4357, 0.1456, 1.801),
        (0.7642, 0.085, None),
        (1.7353, 0.2913, 1.801),
        (1.1012, 0.4248, None),  # 15
        (1.4143, 0.3034, 1.57501),
        (4.8747, d17, None),
        (15.7767, 0.2427, 1.60602),
        (-3.3516, 0.0485, None),
        (INF, 0.3641, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6498688B2/example-1")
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
