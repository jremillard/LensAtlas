"""Zoom lens, 13 elements, 1 to 9.79 mm, f/1.67 to 2.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d22
    1: (0.14, 1.72, 1.12, 0.57, 0.5754653),
    2: (2.95, 0.41, 0.57, 1.12, 0.5729327),
    3: (3.49, 0.16, 1.26, 0.43, 0.5687625),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (2.07795, 0.168969, -0.094189, 0.381082, 3.02251, -5.25468),
    12: (-1.47258, 0.0110992, 0.00989745, 0.0039233, 0.00806045, 0.0),
    13: (-15.2663, -0.00844595, 0.0116641, 0.0210138, -0.000219755, 0.0),
    16: (-6.68992, 0.0381226, -0.0149467, 0.000861184, 0.000812508, -0.0103482),
}  # fmt: skip


def rows(d5, d10, d15, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (9.985, 0.25, 1.84666),  # 1
        (4.715, 1.33, 1.696797),
        (-43.068, 0.04, None),
        (3.699, 0.72, 1.696797),
        (7.666, d5, None),  # 5
        (4.936, 0.13, 1.882997),
        (0.984, 0.65, None),
        (-1.283, 0.29, 1.66532),
        (1.811, 0.34, 1.84666),
        (-16.418, d10, None),  # 10
        (INF, 0.18, None),
        (1.341, 0.77, 1.583126),
        (-3.825, 0.04, None),
        (1.763, 0.14, 1.92286),
        (1.188, d15, None),  # 15
        (2.385, 0.58, 1.583126),
        (-1.984, 0.13, 1.92286),
        (-3.305, d18, None),
        (INF, 0.42, 1.5168),
        (INF, 0.17, 1.55232),  # 20
        (INF, 0.2, 1.55671),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6674580B2/example-3")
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
