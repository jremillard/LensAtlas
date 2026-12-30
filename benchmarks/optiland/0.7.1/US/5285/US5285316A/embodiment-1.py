"""Zoom lens, 11 elements, 5.607 to 42.748 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d10, d11, d13, d19, d21
    1: (0.5, 8.2, 5.3, 7.5, 0.0, 6.029519),
    2: (3.5, 6.4, 4.1, 6.34, 1.16, 6.028466),
    3: (6.5, 4.6, 2.9, 5.03, 2.47, 6.033399),
    4: (8.5, 3.4, 2.1, 4.32, 3.18, 6.037236),
    5: (10.5, 2.2, 1.3, 4.54, 2.96, 6.041755),
    6: (12.5, 1.0, 0.5, 7.5, 0.0, 6.039345),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-0.7312, -4.3416e-05, -1.6484e-06, 7.2691e-09),
    14: (-2.7195, 6.334e-06, 2.8422e-08, 3.061e-12),
}  # fmt: skip


def rows(d5, d10, d11, d13, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (41.171, 1.1, 1.81264),  # 1
        (20.542, 5.41, 1.59143),
        (-70.255, 0.2, None),
        (15.311, 3.21, 1.59143),
        (38.612, d5, None),  # 5
        (71.425, 0.72, 1.83929),
        (6.967, 2.5, None),
        (-8.213, 0.72, 1.7762),
        (8.0, 1.76, 1.85504),
        (-92.558, d10, None),  # 10
        (INF, d11, None),
        (13.647406, 2.5, 1.59143),
        (-181.777, d13, None),
        (11.984229, 3.0, 1.59143),
        (-23.283, 0.5, None),  # 15
        (48.416, 0.72, 1.81264),
        (8.424, 0.48, None),
        (10.069, 2.9, 1.59143),
        (-37.886, d19, None),
        (INF, 6.4, 1.51825),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5285316A/embodiment-1")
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
print(json.dumps(out))
