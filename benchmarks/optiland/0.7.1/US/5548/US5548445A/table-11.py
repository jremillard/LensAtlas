"""Zoom lens for a video camera, 11 elements, 3.5 to 40.76 mm, f/1.82 to 1.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d23
    1: (0.338, 17.663, 5.379, 0.102, 3.714098),
    2: (11.588, 6.413, 0.741, 4.74, 3.620932),
    3: (16.338, 1.663, 4.323, 1.158, 2.831952),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-4.7676626, 5.696264e-05, -2.6435267e-07, 5.86219e-09, 3.1310915e-13),
}  # fmt: skip


def rows(d5, d10, d15, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (34.6363, 0.915, 1.84666),  # 1
        (19.6247, 5.319, 1.63854),
        (-458.2127, 0.0675, None),
        (20.4176, 2.4687, 1.63854),
        (66.4406, d5, None),  # 5
        (84.7363, 0.615, 1.72),
        (5.8535, 2.4975, None),
        (-9.7078, 0.5925, 1.72),
        (6.75, 1.6575, 1.80518),
        (3811.8043, d10, None),  # 10
        (INF, 1.4325, None),
        (16.5615, 3.0, 1.58913),
        (-9.1847, 0.3825, None),
        (-7.6104, 1.0125, 1.84666),
        (-12.8442, d15, None),  # 15
        (37.4579, 1.7175, 1.62041),
        (-20.7303, d17, None),
        (10.6997, 0.8025, 1.8061),
        (6.566, 0.6075, None),
        (10.9574, 2.415, 1.51823),  # 20
        (-20.0065, 1.0, None),
        (INF, 5.0, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5548445A/table-11")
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
