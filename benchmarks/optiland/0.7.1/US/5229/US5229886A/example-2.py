"""Zoom lens, 12 elements, 28.95 to 76.8 mm, f/4.5 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d16, d20, d23
    1: (1.46, 19.72, 1.8, 20.0, 39.96384),
    2: (13.21, 10.15, 11.38, 10.42, 39.64255),
    3: (38.47, 2.26, 19.26, 2.54, 39.4684),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 3.269e-06, -1.442e-09, 1.123e-10, -5.009e-13),
}  # fmt: skip


def rows(d6, d12, d16, d20, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (76.09, 1.8, 1.7725),  # 1
        (25.76, 6.81, None),
        (-456.58, 1.6, 1.7725),
        (46.73, 0.1, None),
        (34.26, 3.9, 1.80518),  # 5
        (81.9, d6, None),
        (61.74, 1.5, 1.80518),
        (24.3, 0.12, None),
        (25.04, 4.0, 1.6968),
        (-119.88, 0.1, None),  # 10
        (37.25, 3.15, 1.6968),
        (-239.59, d12, None),
        (INF, 1.75, None),
        (-53.76, 2.1, 1.80518),
        (-27.21, 1.3, 1.60311),  # 15
        (41.94, d16, None),
        (133.79, 1.3, 1.80518),
        (37.73, 0.42, None),
        (48.38, 4.5, 1.58313),
        (-37.0, d20, None),  # 20
        (138.52, 5.2, 1.65844),
        (-30.71, 1.3, 1.56732),
        (107.87, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5229886A/example-2")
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
