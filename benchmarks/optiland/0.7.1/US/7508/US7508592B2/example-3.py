"""Zoom lens, 17 elements, 24.78 to 67.7 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20, d26, d29
    1: (48.09, 1.35, 16.45, 1.3, 41.556683),
    2: (9.21, 18.9, 6.51, 14.47, 41.528832),
    3: (1.85, 26.53, 1.6, 23.86, 41.610913),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.1528, 3.7704e-06, -5.3623e-10, 6.7695e-12, -1.0431e-14, 7.4566e-18),
    7: (-1.1852, -4.3765e-07, -2.3315e-10, 2.3862e-12, -2.8617e-15, 0.0),
    26: (10.437, 2.8992e-06, 3.8341e-09, -1.2929e-11, 2.185e-14, 0.0),
}  # fmt: skip


def rows(d6, d14, d20, d26, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (124.77, 3.0, 1.744429),  # 1
        (27.48, 14.5, None),
        (-140.0, 2.2, 1.618),
        (170.0, 0.2, None),
        (52.25, 4.0, 1.84666),  # 5
        (69.81, d6, None),
        (60.5, 0.1, 1.55389),
        (63.21, 4.78, 1.772499),
        (12779.25, 5.4, None),
        (111.76, 1.75, 1.761821),  # 10
        (30.78, 8.4, 1.49782),
        (-209.11, 7.53, None),
        (61.32, 4.7, 1.882997),
        (-438.25, d14, None),
        (INF, 1.65, None),  # 15
        (-669.73, 3.4, 1.84666),
        (-36.02, 1.1, 1.696797),
        (60.85, 3.05, None),
        (-42.21, 1.05, 1.729157),
        (-274.34, d20, None),  # 20
        (234.05, 1.1, 1.805181),
        (42.64, 7.14, 1.49782),
        (-33.19, 0.2, None),
        (-605.58, 2.5, 1.772499),
        (-136.8, 0.08, 1.55389),  # 25
        (-130.93, d26, None),
        (40.74, 5.15, 1.49782),
        (-910.23, 1.4, 1.805181),
        (87.9, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7508592B2/example-3")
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
