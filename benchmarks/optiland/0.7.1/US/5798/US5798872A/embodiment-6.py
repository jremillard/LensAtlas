"""Zoom lens, 8 elements, 4.8 to 14.4 mm, f/2.8 to 4.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.24  # no value depends on it

POSITIONS = {  # d2, d7, d10, d16
    1: (1.76145, 11.79949, 8.01872, 1.10574),
    2: (9.00185, 4.55909, 5.89329, 3.23118),
    3: (11.55882, 2.00212, 1.42966, 7.6948),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -0.0001776, -3.08e-06, 1.6998e-09),
    11: (0.0, -0.00035982, -2.9379e-07, -8.1428e-08),
}  # fmt: skip


def rows(d2, d7, d10, d16):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (25.273, 4.0, 1.34139),  # 1
        (-133.2543, d2, None),
        (47.88, 1.0, 1.7725),
        (5.8314, 3.6769, None),
        (-39.1283, 1.0, 1.48749),  # 5
        (16.9614, 2.4, 1.80518),
        (-396.4755, d7, None),
        (INF, 1.0, None),
        (-21.8233, 1.0, 1.58423),
        (-35.4237, d10, None),  # 10
        (7.4903, 4.1749, 1.6779),
        (-37.9091, 0.266, None),
        (21.8535, 1.0, 1.84666),
        (6.5502, 0.8174, None),
        (18.8072, 2.2, 1.7725),  # 15
        (-23.5069, d16, None),
        (INF, 4.0, 1.51633),
        (INF, 1.0, None),
        (INF, 2.1, 1.51633),
        (INF, 4.22, 1.617),  # 20
        (INF, 1.0, None),
        (INF, 0.8, 1.51633),
        (INF, 1.2, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5798872A/embodiment-6")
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
