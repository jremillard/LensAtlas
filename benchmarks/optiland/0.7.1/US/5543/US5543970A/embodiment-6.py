"""Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.22 to 1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d17
    1: (29.605, 1.4, 5.9, 5.0, 9.384994),
    2: (14.196, 16.808, 3.262, 7.638, 9.388214),
    3: (2.0, 29.005, 5.925, 4.975, 9.388775),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00011191, 5.1106e-08, -2.2458e-08),
    11: (0.0, 2.4628e-05, 3.5278e-08, -1.5477e-10),
    13: (0.0, 9.3491e-05, 2.4719e-09, -2.4013e-09),
}  # fmt: skip


def rows(d4, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (30.302, 1.5, 1.84666),  # 1
        (20.312, 1.4, None),
        (21.65, 5.1, 1.713),
        (759.255, d4, None),
        (-89.524, 1.2, 1.7725),  # 5
        (8.475, 3.7, None),
        (73.654, 1.9, 1.84666),
        (-92.584, d8, None),
        (INF, d9, None),
        (17.203, 4.5, 1.7725),  # 10
        (-68.86, 5.8, None),
        (-30.119, 1.3, 1.84666),
        (17.686, 1.6, None),
        (21.977, 4.8, 1.713),
        (-16.65, d15, None),  # 15
        (INF, 5.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-6")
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
