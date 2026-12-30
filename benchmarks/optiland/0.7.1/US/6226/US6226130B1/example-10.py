"""Zoom lens, 14 elements, 1 to 15.41 mm, f/1.65 to 2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d21, d34
    1: (0.17, 6.89, 3.53, 0.2656267),
    2: (5.71, 1.35, 2.55, 1.247707),
    3: (6.76, 0.3, 3.5, 0.311793),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.2178, -0.002194, -0.0002367, 4.52e-05, -8.647e-06),
    26: (-4.68, -0.005845, 0.001788, -0.0002926, 3.446e-05),
}  # fmt: skip


def rows(d5, d13, d21, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (14.679, 0.3, 1.84666),  # 1
        (7.315, 0.94, 1.603112),
        (-59.942, 0.04, None),
        (6.825, 0.58, 1.696797),
        (20.017, d5, None),  # 5
        (14.839, 0.16, 1.882997),
        (1.57, 0.56, None),
        (-5.096, 0.14, 1.882997),
        (7.898, 0.11, None),
        (3.394, 0.55, 1.84666),  # 10
        (-5.13, 0.02, None),
        (-4.356, 0.14, 1.772499),
        (51.492, d13, None),
        (INF, 0.45, None),
        (-14.996, 0.18, 1.804),  # 15
        (4.405, 0.3, None),
        (-13.173, 0.35, 1.60342),
        (-6.245, 0.03, None),
        (4.034, 1.08, 1.583126),
        (-3.337, 0.18, 1.696797),  # 20
        (-5.032, d21, None),
        (3.666, 0.71, 1.48749),
        (-51.198, 0.09, None),
        (-9.824, 0.18, 1.84666),
        (13.203, 0.62, 1.48749),  # 25
        (-3.269, 0.35, None),
        (INF, 0.35, 1.51633),
        (INF, 0.71, None),
        (INF, 0.14, 1.55),
        (INF, 0.28, 1.52),  # 30
        (INF, 3.54, 1.58913),
        (INF, 0.1, 1.55),
        (INF, 0.14, 1.51633),
        (INF, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6226130B1/example-10")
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
