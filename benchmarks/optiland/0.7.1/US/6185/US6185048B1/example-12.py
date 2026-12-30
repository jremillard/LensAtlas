"""Zoom lens, 8 elements, 6.608 to 19.098 mm, f/2.03 to 2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d7, d8, d13, d15
    1: (1.0, 16.2, 8.66, 3.46, 7.54641),
    2: (9.66, 7.55, 5.46, 5.0, 9.156875),
    3: (15.8, 1.5, 1.5, 5.71, 12.405702),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, -4.66054e-05, -1.33346e-06, 6.88261e-08, -1.18171e-09, 1.21868e-12),
    14: (0.0, -9.93375e-05, -9.76311e-07, 3.21037e-07, -1.95172e-08, 3.74139e-10),
}  # fmt: skip


def rows(d2, d7, d8, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (36.688, 4.14, 1.48749),  # 1
        (INF, d2, None),
        (21.75, 1.25, 1.84666),
        (8.054, 5.45, None),
        (-27.511, 1.0, 1.48749),  # 5
        (10.412, 4.5, 1.84666),
        (40.55, d7, None),
        (INF, d8, None),
        (17.583, 3.42, 1.58913),
        (-35.67, 0.2, None),  # 10
        (9.39, 4.35, 1.7725),
        (87.943, 0.9, 1.84666),
        (6.609, d13, None),
        (13.553, 3.28, 1.58913),
        (-30.808, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6185048B1/example-12")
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
