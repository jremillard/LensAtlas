"""Zoom lens, 10 elements, 1 to 12.17 mm, f/1.85 to 2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d17, d23
    1: (0.19, 5.09, 2.08, 0.843585),
    2: (3.92, 1.36, 0.54, 2.391398),
    3: (4.97, 0.31, 1.15, 1.796647),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-1.958, 2.354e-06, -9.759e-05, -0.0002048, 5.77e-05),
    21: (-4.736, -0.009615, -0.001403, -0.002223, -0.000509),
}  # fmt: skip


def rows(d8, d14, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (22.344, 0.48, 1.84666),  # 1
        (8.606, 1.53, None),
        (9.181, 1.55, 1.496999),
        (-62.757, 0.06, None),
        (11.779, 0.89, 1.603112),  # 5
        (108.069, 0.06, None),
        (6.61, 0.74, 1.772499),
        (16.506, d8, None),
        (18.922, 0.18, 1.882997),
        (1.878, 0.74, None),  # 10
        (-2.705, 0.18, 1.696797),
        (3.241, 0.27, None),
        (4.032, 0.45, 1.84666),
        (53.762, d14, None),
        (INF, 0.33, None),  # 15
        (3.227, 0.67, 1.583126),
        (-12.252, d17, None),
        (3.711, 0.21, 1.84666),
        (1.59, 0.05, None),
        (1.731, 0.94, 1.583126),  # 20
        (-4.201, 1.21, None),
        (INF, 1.17, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6049431A/example-3")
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
