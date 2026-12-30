"""Zoom lens, 14 elements, 109.16 to 163.74 mm, f/3.6 to 4.5. Optiland 0.7.1.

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

POSITIONS = {  # d12, d29
    1: (43.99, 187.665219),
    2: (26.95, 216.468008),
    3: (15.58, 245.298809),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.09936, 8.342e-09, -1.715e-11, -1.296e-15, -3.102e-19),
    18: (-2.984, 8.658e-08, 1.153e-11, 4.377e-15, -3.353e-18),
}  # fmt: skip


def rows(d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (536.79, 5.12, 1.51633),  # 1
        (-1536.51, 0.2, None),
        (117.25, 4.5, 1.60311),
        (61.61, 5.95, None),
        (90.81, 13.18, 1.51633),  # 5
        (-427.89, 16.68, None),
        (207.06, 3.0, 1.60311),
        (36.39, 13.51, None),
        (-59.95, 2.8, 1.60311),
        (320.32, 0.2, None),  # 10
        (83.62, 4.96, 1.834),
        (2522.71, d12, None),
        (INF, 4.3, None),
        (273.13, 5.46, 1.6968),
        (-202.55, 3.87, None),  # 15
        (-59.08, 3.0, 1.7859),
        (-75.05, 0.52, None),
        (114.91, 5.53, 1.51823),
        (-436.85, 15.77, None),
        (-161.3, 2.97, 1.8061),  # 20
        (109.11, 2.02, None),
        (106.68, 8.62, 1.497),
        (-133.59, 0.2, None),
        (287.05, 2.97, 1.834),
        (128.21, 3.4, None),  # 25
        (-3067.63, 5.65, 1.51633),
        (-93.98, 0.13, None),
        (-845.75, 5.64, 1.51633),
        (-102.21, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5781349A/example-7")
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
