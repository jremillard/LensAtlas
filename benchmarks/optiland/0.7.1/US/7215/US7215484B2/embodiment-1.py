"""Zoom lens, 8 elements, 8.14 to 22.93 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d12, d14, d18
    1: (15.005, 7.016, 4.307, 0.62468),
    2: (5.97, 13.65, 3.603, 0.594203),
    3: (1.408, 22.801, 2.1, 0.579542),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -0.00044582, -1.508e-06, -2.5544e-07, 2.5486e-09, -5.7317e-11, 2.5315e-13),
    7: (0.0, -0.00033086, 2.0969e-06, -7.697e-07, 4.4874e-08, -1.0185e-09, 0.0),
    13: (0.0, -0.00028379, 1.5739e-05, -8.9194e-07, -1.6144e-08, 1.1044e-09, -2.6867e-11),
    14: (0.0, -0.00024299, 1.2696e-05, -9.7334e-07, 7.6427e-09, -1.3462e-10, -1.0706e-12),
}  # fmt: skip


def rows(d5, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (153.079, 0.95, 1.883),  # 1
        (7.847, 0.05, 1.51313),
        (6.691, 2.02, None),
        (11.862, 1.89, 1.84666),
        (43.804, d5, None),  # 5
        (INF, 0.5, None),
        (8.567, 1.74, 1.76802),
        (-32.146, 0.45, 1.60342),
        (5.047, 2.34, 1.72916),
        (-44.729, 0.26, None),  # 10
        (10.109, 0.55, 1.71736),
        (4.431, d12, None),
        (29.514, 2.0, 1.525),
        (-23.0, d14, None),
        (INF, 0.39, 1.5488),  # 15
        (INF, 0.43, None),
        (INF, 0.5, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7215484B2/embodiment-1")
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
