"""Zoom lens, 6 elements, 1 to 2.826 mm, f/2.88 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (2.345, 1.281, 0.279, 0.183),
    2: (1.199, 1.909, 0.279, 0.183),
    3: (0.33, 3.258, 0.279, 0.183),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.837, 0.2477, -0.058783, 0.0, 0.0),
    6: (-0.2459, -0.050755, 0.15749, -1.1053, 2.361),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (11.736, 0.124, 1.7725),  # 1
        (0.8326, 0.354, None),
        (1.5333, 0.17, 1.84666),
        (3.3112, d4, None),
        (INF, 0.012, None),  # 5
        (0.705, 0.324, 1.8061),
        (1.478, 0.1, 1.92286),
        (0.6343, 0.088, None),
        (2.618, 0.171, 1.72916),
        (-2.4627, d10, None),  # 10
        (2.1716, 0.193, 1.497),
        (82.9807, d12, None),
        (INF, 0.406, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7133215B2/example-3")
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
