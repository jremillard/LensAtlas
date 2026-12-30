"""Zoom lens, 9 elements, 8 to 38 mm, f/2.8 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.4  # no value depends on it

POSITIONS = {  # d3, d9, d14, d16
    1: (0.8, 20.29, 9.32, 1.63),
    2: (6.11, 14.98, 12.04, 1.31),
    3: (10.78, 10.31, 14.87, 1.4),
    4: (18.22, 2.87, 20.73, 2.91),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -7.5433e-05, -6.2067e-07, 5.1962e-10),
    10: (0.0, -0.00011966, 3.3551e-07, -2.0473e-10),
    11: (0.0, 0.00010574, 4.9431e-08, 3.3e-08),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (35.447, 1.0, 1.84666),  # 1
        (23.573, 3.15, 1.72916),
        (-1427.111, d3, None),
        (34.168, 0.8, 1.883),
        (8.472, 3.26, None),  # 5
        (-22.545, 0.8, 1.72916),
        (22.545, 0.39, None),
        (12.988, 2.3, 1.82114),
        (93.473, d9, None),
        (10.08, 2.81, 1.58636),  # 10
        (-22.888, 0.1, None),
        (6.11, 2.01, 1.497),
        (10.452, 1.15, 1.84666),
        (4.661, d14, None),
        (14.238, 2.2, 1.6968),  # 15
        (50.018, d16, None),
        (INF, 1.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.8, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853496B2/embodiment-5")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
