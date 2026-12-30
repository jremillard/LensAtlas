"""Zoom lens, 11 elements, 9.75 to 28 mm, f/0.97 to 1.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (28.08, 1.601, 0.08775735),
    2: (13.592, 9.731, 0.08782323),
    3: (1.1, 29.863, 0.0877602),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (66.826, 1.2, 1.7725),  # 1
        (38.947, 2.1, None),
        (-64.082, 1.2, 1.7725),
        (21.517, 2.8, 1.84666),
        (66.539, d5, None),  # 5
        (154.797, 1.1, 1.84666),
        (21.951, 4.9, 1.7725),
        (-61.27, 0.1, None),
        (38.003, 3.1, 1.7725),
        (-135.612, d10, None),  # 10
        (INF, 1.5, None),
        (11.467, 5.0, 1.7725),
        (15.14, 2.8, None),
        (-139.975, 1.6, 1.7569),
        (8.925, 2.3, None),  # 15
        (-46.329, 1.9, 1.7725),
        (-16.484, 0.1, None),
        (15.006, 2.7, 1.7725),
        (-42.687, 1.0, None),
        (INF, 8.5, 1.45851),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-19")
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
