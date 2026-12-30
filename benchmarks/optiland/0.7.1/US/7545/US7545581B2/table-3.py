"""Zoom projection lens, 12 elements, 15.94 to 30.9 mm, f/2.29 to 3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d7, d19, d23
    1: (23.29, 34.0, 0.4959122),
    2: (7.93, 47.45, 0.4829925),
    3: (1.04, 59.15, 0.476197),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-8.15768, 7.64424e-05, -1.82882e-07, 1.62597e-09, -7.77914e-12, 2.57545e-14),
    7: (0.0, -8.0632e-06, -1.62994e-08, -1.92862e-12, -2.17968e-13, 0.0),
    14: (114.147, 3.33249e-05, 1.89204e-08, 1.76597e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (28.107, 2.17, 1.8208),  # 1
        (11.904, 6.18, None),
        (-39.176, 5.7, 1.70154),
        (40.479, 7.66, 1.80518),
        (-33.708, 1.8, None),  # 5
        (-13.671, 6.34, 1.81474),
        (-24.545, d7, None),
        (27.854, 4.95, 1.48749),
        (-164.307, 0.2, None),
        (43.524, 3.39, 1.497),  # 10
        (-846.101, 7.08, None),
        (-34.047, 1.0, 1.7725),
        (26.63, 4.06, 1.5425),
        (-182.466, 0.2, None),
        (33.154, 6.39, 1.497),  # 15
        (-27.304, 0.28, None),
        (-518.291, 1.34, 1.834),
        (19.6, 8.64, 1.53172),
        (-35.107, d19, None),
        (-100.0, 3.0, 1.8061),  # 20
        (-44.0, 0.63, None),
        (INF, 3.0, 1.48745),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7545581B2/table-3")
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
