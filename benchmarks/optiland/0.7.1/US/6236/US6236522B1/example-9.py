"""Zoom lens, 6 elements, 39.141 to 116.399 mm, f/4.63 to 10.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d13
    1: (2.0, 2.983, 15.362, 9.654974),
    2: (4.635, 7.11, 7.213, 31.681385),
    3: (9.252, 9.587, 2.0, 69.26784),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.5471, 7.3179e-05, 3.4311e-07, -3.169e-09, 5.2761e-11),
    12: (-1.1762, 1.7941e-05, 1.1873e-07, -1.238e-09, 2.2509e-12),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-45.8043, 1.8, 1.78472),  # 1
        (-13020.0, 0.15, None),
        (22.6851, 2.3, 1.51823),
        (100.1938, d4, None),
        (25.7444, 2.1, 1.6727),  # 5
        (124.6226, 0.9, None),
        (INF, d7, None),
        (-15.5516, 1.6, 1.78472),
        (-22.1916, 3.5304, None),
        (167.7255, 3.8, 1.497),  # 10
        (-16.9846, d11, None),
        (-14.2854, 1.9, 1.497),
        (87.4736, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6236522B1/example-9")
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
