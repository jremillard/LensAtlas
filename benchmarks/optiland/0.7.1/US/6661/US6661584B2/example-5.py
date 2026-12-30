"""Zoom lens, 11 elements, 38 to 170.4 mm, f/4.6 to 12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d16, d22
    1: (1.59, 4.35, 13.13, 7.369289),
    2: (4.77, 4.65, 8.94, 19.093892),
    3: (16.16, 5.15, 0.92, 80.152922),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, 1.13481e-05, 1.48962e-07, -1.12879e-09, -1.69994e-12),
}  # fmt: skip


def rows(d4, d9, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-22.251, 0.9, 1.84666),  # 1
        (-30.54, 0.12, None),
        (35.958, 2.55, 1.48749),
        (-38.566, d4, None),
        (-31.593, 1.0, 1.772499),  # 5
        (54.129, 1.17, None),
        (132.695, 1.69, 1.805181),
        (-28.514, 0.7, None),
        (INF, d9, None),
        (-11.487, 0.8, 1.834),  # 10
        (-19.13, 1.34, None),
        (-43.006, 1.82, 1.48749),
        (-14.894, 1.74, None),
        (50.573, 0.8, 1.84666),
        (20.423, 3.76, 1.583126),  # 15
        (-21.193, d16, None),
        (-43.267, 2.8, 1.84666),
        (-18.932, 0.3, None),
        (-21.381, 1.3, 1.772499),
        (219.988, 4.12, None),  # 20
        (-17.66, 1.45, 1.772499),
        (-102.25, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6661584B2/example-5")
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
