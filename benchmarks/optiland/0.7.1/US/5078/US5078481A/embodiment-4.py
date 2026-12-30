"""Zoom lens, 11 elements, 36.19 to 109 mm, f/2.8 to 6.8. Optiland 0.7.1.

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

POSITIONS = {  # d4, d14, d20, d22
    1: (21.9, 12.74, 2.33, 8.976393),
    2: (10.06, 3.54, 13.98, 24.121377),
    3: (0.96, 0.48, 20.72, 46.847212),
}


def rows(d4, d14, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-70.39, 1.7, 1.7725),  # 1
        (28.43, 2.74, None),
        (34.05, 4.43, 1.72825),
        (840.53, d4, None),
        (48.56, 2.94, 1.51633),  # 5
        (-79.92, 0.2, None),
        (31.72, 4.9, 1.57135),
        (-26.41, 4.02, 1.84666),
        (783.46, 2.0, None),
        (INF, 4.2, None),  # 10
        (64.27, 0.83, 1.834),
        (27.05, 1.47, None),
        (57.96, 3.2, 1.69895),
        (-40.65, d14, None),
        (126.64, 4.08, 1.58144),  # 15
        (-34.65, 4.01, None),
        (-25.41, 1.2, 1.834),
        (670.05, 0.82, None),
        (-146.99, 1.5, 1.62299),
        (72.48, d20, None),  # 20
        (-95.96, 2.0, 1.60311),
        (-243.02, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5078481A/embodiment-4")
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
