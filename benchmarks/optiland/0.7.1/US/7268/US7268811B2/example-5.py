"""Zoom lens, 10 elements, 28.9 to 101.35 mm, f/3.9 to 5.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d14, d18, d20
    1: (3.19, 19.66, 7.33, 0.59, 38.351386),
    2: (13.49, 9.96, 3.57, 12.07, 38.342912),
    3: (35.16, 2.74, 0.58, 23.81, 38.337778),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-2.17667, 6.08145e-05, 2.914e-07, 7.21778e-10, -6.40744e-12),
    20: (-1408.41, 3.34051e-06, -1.14059e-08, 3.97146e-12, 3.81791e-14),
}  # fmt: skip


def rows(d3, d9, d14, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (57.941, 7.43, 1.696797),  # 1
        (-166.114, 1.8, 1.84666),
        (436.908, d3, None),
        (183.345, 1.4, 1.743198),
        (14.866, 5.68, None),  # 5
        (-57.304, 1.1, 1.712995),
        (30.17, 0.12, None),
        (24.075, 3.39, 1.84666),
        (479.14, d9, None),
        (INF, 0.4, None),  # 10
        (35.55, 2.42, 1.696797),
        (-58.869, 0.41, None),
        (-33.069, 1.0, 1.84666),
        (-243.194, d14, None),
        (18.423, 3.74, 1.48749),  # 15
        (-63.379, 9.49, None),
        (-29.726, 1.8, 1.58306),
        (-50.337, d18, None),
        (-259.166, 1.5, 1.49171),
        (428.319, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7268811B2/example-5")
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
