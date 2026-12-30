"""Zoom lens, 11 elements, 37 to 100 mm, f/5.1 to 8.2. Optiland 0.7.1.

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

POSITIONS = {  # d5, d15, d20
    1: (2.0, 14.909, 7.651692),
    2: (6.951, 8.239, 26.82323),
    3: (18.645, 2.528, 41.03619),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (0.0, 4.8419e-05, -2.097e-07, 3.5563e-09, -2.2868e-11, 2.0713e-13),
}  # fmt: skip


def rows(d5, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (49.17, 1.5, 1.84666),  # 1
        (30.506, 2.8, 1.5168),
        (108.846, 0.15, None),
        (18.317, 3.2, 1.5168),
        (43.207, d5, None),  # 5
        (-21.905, 1.0, 1.7725),
        (10.811, 0.1, None),
        (12.722, 1.4, 1.80518),
        (412.402, 3.5, None),
        (47.403, 1.5, 1.51728),  # 10
        (-20.724, 0.197, None),
        (-44.823, 1.0, 1.8335),
        (79.857, 0.15, None),
        (39.586, 3.3, 1.6968),
        (-18.541, d15, None),  # 15
        (-20.383, 2.3, 1.5834),
        (-17.537, 2.0, None),
        (-12.354, 1.1, 1.7545),
        (50.16, 2.7, 1.80741),
        (-80.067, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4983027A/embodiment-10")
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
