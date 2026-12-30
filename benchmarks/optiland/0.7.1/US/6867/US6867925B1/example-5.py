"""Zoom lens for a video or digital camera, 13 elements, 4.4 to 30 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d13, d22, d24, d28
    1: (0.5, 37.39, 2.36, 7.04, -0.0029),
    2: (4.42, 11.07, 3.29, 14.39, -0.0027),
    3: (21.02, 3.0, 4.13, 20.96, 0.0014),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-14.162, 2.9574e-05, 3.5689e-07, -1.2293e-08, 7.8502e-11),
}  # fmt: skip


def rows(d5, d13, d22, d24, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (54.955, 1.0, 1.84666),  # 1
        (35.693, 3.8, 1.63854),
        (215.41, 0.2, None),
        (33.125, 2.5, 1.60311),
        (79.47, d5, None),  # 5
        (35.437, 0.6, 1.7725),
        (8.468, 3.2, None),
        (33.849, 0.6, 1.72916),
        (11.621, 1.9, None),
        (-699.561, 0.6, 1.72916),  # 10
        (18.081, 1.5, None),
        (15.549, 2.5, 1.80518),
        (86.274, d13, None),
        (16.025, 3.0, 1.6935),
        (-66.188, 0.2, None),  # 15
        (12.059, 3.6, 1.6968),
        (-16.791, 0.6, 1.834),
        (12.287, 1.5, None),
        (26.529, 1.0, 1.80518),
        (11.35, 1.0, None),  # 20
        (56.965, 2.0, 1.48749),
        (-15.33, d22, None),
        (19.824, 1.8, 1.48749),
        (-107.501, d24, None),
        (INF, 1.75, 1.5488),  # 25
        (INF, 0.2, None),
        (INF, 1.75, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6867925B1/example-5")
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
