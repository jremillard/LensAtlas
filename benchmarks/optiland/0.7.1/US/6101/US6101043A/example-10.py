"""Zoom lens, 11 elements, 5.1 to 48.9 mm, f/2.5 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d10, d14, d20, d22
    1: (0.5, 12.722, 6.807, 1.0, 3.402634),
    2: (13.232, 5.49, 3.687, 4.12, 3.418202),
    3: (20.307, 0.5, 0.2, 7.607, 3.449773),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00070923, -1.6701e-05, 4.4246e-07, 0.0),
    10: (0.0, 0.00042937, -6.2961e-06, -2.2968e-07, 1.9206e-08),
    12: (0.0, -0.00022084, 2.4082e-05, -3.0206e-06, 1.4784e-07),
    14: (0.0, -6.7988e-05, 2.3632e-05, -2.8969e-06, 1.4902e-07),
    19: (0.0, -0.0013544, 1.3398e-05, -2.1612e-07, 0.0),
    20: (0.0, -5.8348e-05, 5.9161e-05, -4.8072e-07, 0.0),
}  # fmt: skip


def rows(d5, d10, d14, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (42.418, 0.8, 1.84823),  # 1
        (23.948, 3.442, 1.48749),
        (-157.257, 0.1, None),
        (19.745, 2.46, 1.4931),
        (71.793, d5, None),  # 5
        (25.259, 0.65, 1.7725),
        (6.903, 3.256, None),
        (-8.565, 0.7, 1.7725),
        (7.817, 1.712, 1.84666),
        (-51.478, d10, None),  # 10
        (INF, 0.5, None),
        (8.881, 1.71, 1.75106),
        (-447.355, 0.6, 1.84666),
        (15.336, d14, None),
        (6.974, 2.615, 1.48749),  # 15
        (74.803, 0.1, None),
        (7.833, 3.107, 1.48749),
        (-16.439, 0.125, None),
        (-89.359, 2.269, 1.84951),
        (8.21, d20, None),  # 20
        (INF, 3.4, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6101043A/example-10")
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
