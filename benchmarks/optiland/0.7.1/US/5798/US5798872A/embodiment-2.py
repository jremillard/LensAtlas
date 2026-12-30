"""Zoom lens, 9 elements, 4.8 to 19.2 mm, f/2.8 to 4.52. Optiland 0.7.1.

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

POSITIONS = {  # d2, d7, d11, d17
    1: (1.21911, 12.78374, 9.63508, 1.0),
    2: (8.77823, 5.22462, 6.89535, 3.73973),
    3: (12.00073, 2.00212, 1.5, 9.13508),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -0.0003398, -1.852e-05, -1.7438e-08),
    12: (0.0, -0.00024947, 3.4277e-08, -7.8226e-08),
}  # fmt: skip


def rows(d2, d7, d11, d17):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (20.6636, 4.8, 1.48749),  # 1
        (-533.1705, d2, None),
        (31.7012, 1.0, 1.7725),
        (4.7345, 4.2362, None),
        (23.3134, 1.0, 1.48749),  # 5
        (18.3749, 2.8, 1.72825),
        (22.8073, d7, None),
        (INF, 1.0, None),
        (8.6138, 1.0, 1.6968),
        (4.4182, 2.5, 1.56138),  # 10
        (12.2819, d11, None),
        (7.5867, 2.9721, 1.713),
        (-232.4255, 0.15, None),
        (27.2266, 0.9866, 1.84666),
        (7.0388, 1.6607, None),  # 15
        (20.388, 2.2, 1.7725),
        (-20.2739, d17, None),
        (INF, 4.0, 1.51633),
        (INF, 1.0, None),
        (INF, 2.1, 1.51633),  # 20
        (INF, 4.22, 1.617),
        (INF, 1.0, None),
        (INF, 0.8, 1.51633),
        (INF, 1.9798, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5798872A/embodiment-2")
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
