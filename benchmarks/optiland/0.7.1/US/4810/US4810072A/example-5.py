"""Zoom lens, 10 elements, 29 to 67.8 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d18, d21
    1: (30.367, 0.34, 2.15, 37.10239),
    2: (9.543, 6.285, 11.075, 37.10075),
    3: (0.635, 12.23, 20.0, 37.10209),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.3e-06, 3.24e-10, 3.32e-12),
}  # fmt: skip


def rows(d6, d17, d18, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (63.31, 1.85, 1.70154),  # 1
        (18.64, 7.0, None),
        (-273.91, 1.5, 1.757),
        (50.97, 2.4, None),
        (33.37, 3.6, 1.76182),  # 5
        (160.82, d6, None),
        (37.72, 3.0, 1.6516),
        (1872.09, 1.7, None),
        (INF, 0.7, None),
        (27.69, 3.4, 1.60311),  # 10
        (60.88, 0.27, None),
        (19.23, 4.3, 1.51633),
        (52.47, 1.15, None),
        (200350.68, 2.94, 1.80518),
        (16.02, 1.9, None),  # 15
        (92.54, 2.6, 1.7495),
        (-41.24, d17, None),
        (INF, d18, None),
        (-62.55, 1.3, 1.72),
        (183.6, 3.5, 1.54869),  # 20
        (-46.52, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4810072A/example-5")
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
