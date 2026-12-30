"""Zoom projection lens, 9 elements, 28 to 33.6 mm, f/2 to 2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d7, d14, d18
    1: (10.92, 7.78, 7.27, 0.6, 7.541033),
    2: (8.74, 5.02, 10.53, 2.28, 7.540025),
    3: (6.98, 1.81, 13.77, 4.0, 7.468365),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.458e-05, -5.5807e-08, 6.15709e-11, -1.19603e-12),
}  # fmt: skip


def rows(d2, d4, d7, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (145.54, 1.4, 1.48749),  # 1
        (16.18, d2, None),
        (22.67, 4.1, 1.64769),
        (240.05, d4, None),
        (38.88, 3.42, 1.67003),  # 5
        (-54.53, 1.2, 1.84666),
        (1271.34, d7, None),
        (28.25, 1.5, 1.53172),
        (19.2, 4.0, None),
        (-12.0, 1.74, 1.84666),  # 10
        (88.16, 6.9, 1.497),
        (-17.85, 0.2, None),
        (-143.17, 4.47, 1.834),
        (-29.84, d14, None),
        (76.62, 5.04, 1.835),  # 15
        (-70.92, 5.29, None),
        (INF, 29.2, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6587279B2/lens-table-1")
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
