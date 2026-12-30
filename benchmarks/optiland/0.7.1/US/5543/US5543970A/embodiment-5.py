"""Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.22 to 1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d17
    1: (29.718, 1.4, 5.9, 5.0, 8.638984),
    2: (14.232, 16.886, 2.845, 8.055, 8.642253),
    3: (2.0, 29.118, 5.389, 5.511, 8.642355),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00011066, 4.4095e-08, -2.1307e-08),
    11: (0.0, 4.1741e-05, -2.0002e-07, 7.9117e-10),
    15: (0.0, 5.0386e-05, 3.4063e-07, -1.3662e-09),
}  # fmt: skip


def rows(d4, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (30.183, 1.5, 1.84666),  # 1
        (20.331, 1.4, None),
        (21.715, 5.1, 1.713),
        (811.155, d4, None),
        (-77.17, 1.2, 1.7725),  # 5
        (8.605, 3.7, None),
        (80.775, 1.9, 1.84666),
        (-81.441, d8, None),
        (INF, d9, None),
        (17.539, 4.4, 1.7725),  # 10
        (-54.179, 5.3, None),
        (-28.0, 1.9, 1.84666),
        (18.529, 1.9, None),
        (20.769, 4.8, 1.713),
        (-18.169, d15, None),  # 15
        (INF, 5.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-5")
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
