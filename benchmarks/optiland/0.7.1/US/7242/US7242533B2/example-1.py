"""Zoom lens, 7 elements, 16.99 to 50.23 mm, f/3.51 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.85  # no value depends on it

POSITIONS = {  # d6, d15
    1: (42.0, 28.95),
    2: (17.72, 40.31),
    3: (1.0, 63.46),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (3.295, 4.3236e-05, -1.7248e-07, 2.1616e-10),
    4: (-0.287, 3.1576e-05, -2.0111e-07, -4.2705e-10),
    15: (-0.36, 6.7369e-05, 1.8175e-07, 8.3343e-10),
}  # fmt: skip


def rows(d6, d15):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (105.666, 2.2, 1.58913),  # 1
        (15.384, 4.09, None),
        (36.862, 2.4, 1.52542),
        (15.84, 5.67, None),
        (22.47, 3.74, 1.6727),  # 5
        (48.57, d6, None),
        (INF, 1.0, None),
        (24.102, 4.3, 1.65844),
        (INF, 5.92, None),
        (-33.714, 1.94, 1.76182),  # 10
        (99.929, 0.3, None),
        (20.32, 4.08, 1.48749),
        (-39.677, 4.7, None),
        (-58.904, 2.5, 1.52542),
        (-62.01, d15, None),  # 15
        (INF, 0.62, 1.51633),
        (INF, 1.21, None),
        (INF, 0.45, 1.542),
        (INF, 2.8, 1.54424),
        (INF, 0.15, None),  # 20
        (INF, 0.76, 1.5231),
        (INF, 1.06, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7242533B2/example-1")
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
