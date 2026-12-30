"""Zoom lens, 9 elements, 5.524 to 15.914 mm, f/2.78 to 4.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.28  # no value depends on it

POSITIONS = {  # d3, d9, d10, d16, d18
    1: (0.6836, 8.4251, 5.3747, 1.9272, 5.082329),
    2: (4.781, 4.3267, 3.2145, 3.5002, 5.670727),
    3: (7.8162, 1.3, 0.936, 3.547, 7.902924),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.2184, -0.00071086, 2.9893e-05, -3.3152e-06, 1.3762e-07),
}  # fmt: skip


def rows(d3, d9, d10, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (18.1384, 1.2, 1.84666),  # 1
        (12.8515, 5.173, 1.60311),
        (229.0224, d3, None),
        (41.3044, 0.7827, 1.6516),
        (5.1749, 3.535, None),  # 5
        (-33.2963, 0.7, 1.56384),
        (20.7633, -0.0132, None),
        (8.2198, 1.7596, 1.80518),
        (13.1948, d9, None),
        (INF, d10, None),  # 10
        (12.3402, 3.6983, 1.6779),
        (-11.8524, 0.858, None),
        (11.4834, 2.355, 1.60311),
        (-18.6404, 0.1297, None),
        (48.4996, 0.7, 1.84666),  # 15
        (5.5496, d16, None),
        (14.2502, 1.7219, 1.58913),
        (-86.9086, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("USRE40582E/example-8")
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
