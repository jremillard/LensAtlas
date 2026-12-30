"""Zoom lens, 6 elements, 39.3 to 114.999 mm, f/4.76 to 11.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12
    1: (12.47, 9.12),
    2: (5.34, 35.15),
    3: (1.75, 73.63),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (8.736, 8.26111e-05, 4.49796e-07, 5.40741e-09, 2.28243e-11),
    8: (-12.047, -6.31438e-05, -4.92012e-07, 5.21615e-09, -1.44081e-10),
    11: (0.0, 1.33628e-05, -5.57217e-08, 5.34173e-09, -2.55185e-12),
}  # fmt: skip


def rows(d6, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (229.354, 1.45, 1.6935),  # 1
        (64.252, 3.65, None),
        (98.735, 1.7, 1.6727),
        (19.938, 7.98, 1.56384),
        (-13.933, 1.0, None),  # 5
        (INF, d6, None),
        (-61.59, 1.6, 1.58313),
        (82.135, 0.96, None),
        (50.096, 3.72, 1.54814),
        (-34.881, 4.52, None),  # 10
        (-9.903, 1.55, 1.713),
        (-42.54, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6480342B1/embodiment-9")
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
