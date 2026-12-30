"""Zoom lens, 24 elements, 28.8 to 291.99 mm, f/3.45 to 5.65. Optiland 0.7.1.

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

POSITIONS = {  # d5, d14, d22, d27, d35, d41, d43
    1: (1.8, 39.69, 2.34, 16.95, 1.99, 8.18, 38.999891),
    2: (28.59, 9.69, 13.21, 6.08, 7.4, 34.52, 38.978516),
    3: (62.92, 1.0, 16.29, 3.0, 2.03, 43.72, 38.925013),
}


def rows(d5, d14, d22, d27, d35, d41, d43):
    """Surfaces 1 to 43: radius, thickness, index."""
    return [
        (98.551, 3.0, 1.834),  # 1
        (59.47, 8.7, 1.496999),
        (1004.462, 0.15, None),
        (68.082, 6.31, 1.496999),
        (830.984, d5, None),  # 5
        (282.673, 1.9, 1.772499),
        (21.675, 6.52, None),
        (-153.161, 1.6, 1.834807),
        (53.032, 0.15, None),
        (35.15, 3.49, 1.698947),  # 10
        (134.601, 3.08, None),
        (-37.255, 1.4, 1.834807),
        (119.074, 3.4, 1.84666),
        (-62.45, d14, None),
        (INF, 1.4, None),  # 15
        (133.785, 1.5, 1.805181),
        (54.93, 4.41, 1.48749),
        (-58.595, 0.15, None),
        (77.676, 2.84, 1.48749),
        (-177.325, 0.15, None),  # 20
        (44.747, 2.94, 1.572501),
        (304.019, d22, None),
        (-123.489, 1.5, 1.651597),
        (183.723, 1.46, None),
        (-78.748, 1.5, 1.622992),  # 25
        (30.113, 3.6, 1.805181),
        (113.618, d27, None),
        (446.193, 1.5, 1.84666),
        (35.578, 6.64, 1.48749),
        (-39.083, 0.15, None),  # 30
        (171.593, 3.26, 1.517417),
        (-89.047, 0.15, None),
        (36.619, 6.41, 1.496999),
        (-61.736, 1.5, 1.806098),
        (-142.697, d35, None),  # 35
        (234.444, 1.5, 1.834807),
        (23.318, 0.48, None),
        (24.136, 9.74, 1.620041),
        (-29.954, 0.15, None),
        (-31.189, 1.8, 1.712995),  # 40
        (42.831, d41, None),
        (-60.465, 4.0, 1.48749),
        (-39.054, d43, None),  # 43
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7196851B2/example-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
