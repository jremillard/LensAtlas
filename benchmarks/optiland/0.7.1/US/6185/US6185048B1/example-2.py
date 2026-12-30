"""Zoom lens, 9 elements, 5.33 to 15.45 mm, f/2.79 to 3.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d9, d10, d16, d18
    1: (0.903, 9.247, 3.751, 3.894, 5.518874),
    2: (5.403, 4.746, 2.293, 3.917, 6.952726),
    3: (8.75, 1.4, 0.936, 3.51, 8.716621),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.00038188, -5.4534e-06, -5.0916e-07, 1.5222e-08),
    11: (-0.2184, -0.00070868, 2.5182e-05, -3.9567e-06, 1.7645e-07),
}  # fmt: skip


def rows(d4, d9, d10, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (17.5585, 1.2, 1.84666),  # 1
        (12.72, 1.068, None),
        (16.3917, 3.679, 1.6968),
        (-84.4913, d4, None),
        (-48.298, 0.84, 1.7725),  # 5
        (5.3611, 1.827, None),
        (19.9998, 0.6, 1.48749),
        (8.1444, 1.8, 1.84666),
        (18.379, d9, None),
        (INF, d10, None),  # 10
        (5.9522, 2.3, 1.58913),
        (-23.5594, 0.15, None),
        (8.1391, 1.5, 1.60311),
        (19.5373, 0.1, None),
        (12.8481, 0.7, 1.84666),  # 15
        (4.0598, d16, None),
        (9.9038, 2.1, 1.6968),
        (-33.9009, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6185048B1/example-2")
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
