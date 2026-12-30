"""Zoom lens, 11 elements, 28.8 to 101.92 mm, f/4.3 to 9. Optiland 0.7.1.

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

POSITIONS = {  # d2, d5, d9, d15, d21
    1: (2.06, 11.63, 2.45, 8.24, 8.13585),
    2: (2.88, 7.42, 4.54, 3.4, 27.062594),
    3: (1.93, 1.23, 7.97, 0.72, 55.893151),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (4.43474, -0.000130628, -1.19449e-06, -1.10915e-08),
    14: (1.23309, 1.35869e-05, 3.45466e-07, 4.40662e-10),
}  # fmt: skip


def rows(d2, d5, d9, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-2676.553, 2.7, 1.620041),  # 1
        (-62.055, d2, None),
        (-32.412, 1.2, 1.772499),
        (35.498, 2.2, 1.84666),
        (233.581, d5, None),  # 5
        (18.701, 1.0, 1.84666),
        (12.635, 3.7, 1.48749),
        (-26.993, 0.8, None),
        (INF, d9, None),
        (-24.318, 1.0, 1.805181),  # 10
        (-54.847, 0.33, None),
        (-27.761, 6.15, 1.568832),
        (-11.539, 0.3, None),
        (-20.096, 2.4, 1.583126),
        (-14.0, d15, None),  # 15
        (-32.265, 2.4, 1.84666),
        (-19.601, 0.3, None),
        (-38.07, 1.3, 1.804),
        (-549.177, 4.72, None),
        (-14.579, 1.5, 1.696797),  # 20
        (148.117, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-31")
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
