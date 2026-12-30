"""Zoom lens, 10 elements, 3 to 30 mm, f/1.78 to 2.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.15  # no value depends on it

POSITIONS = {  # d5, d10, d11, d17, d19, d24
    1: (0.8, 13.593, 7.2, 2.16, 0.9, 1.258145),
    2: (13.25, 3.529, 4.098, 2.004, 4.158, 1.258591),
    3: (25.013, 1.0, 1.2, 3.319, 5.742, 1.257498),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.00021323, 1.9758e-06, -4.9757e-08, 4.6641e-11),
    12: (0.0, -0.00058821, 9.5721e-06, -1.1022e-06, 2.0949e-08),
    18: (0.0, -0.00026826, 2.8801e-05, -5.758e-06, 3.1384e-07),
}  # fmt: skip


def rows(d5, d10, d11, d17, d19, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (49.7073, 1.3, 1.84666),  # 1
        (30.4691, 4.5491, 1.60311),
        (-725.2157, 0.15, None),
        (27.5499, 2.7, 1.60311),
        (68.1671, d5, None),  # 5
        (43.536, 0.8, 1.6968),
        (4.7795, 3.6815, None),
        (-13.8668, 0.7, 1.48749),
        (9.6896, 2.618, 1.80518),
        (35.1743, d10, None),  # 10
        (INF, d11, None),
        (7.0659, 2.8, 1.59008),
        (-22.9815, 0.15, None),
        (26.1008, 1.6404, 1.72),
        (-95.9771, 0.15, None),  # 15
        (38.8657, 0.7106, 1.80518),
        (6.1862, d17, None),
        (9.9051, 2.9, 1.59008),
        (-19.2302, d19, None),
        (INF, 2.9, 1.54771),  # 20
        (INF, 1.6, 1.52427),
        (INF, 1.0, None),
        (INF, 0.75, 1.48749),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5570233A/embodiment-2")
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
