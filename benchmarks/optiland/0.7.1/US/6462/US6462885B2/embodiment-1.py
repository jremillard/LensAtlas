"""Zoom lens, 16 elements, 29 to 101.37 mm, f/4.54 to 5.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d23, d29
    1: (1.89, 12.99, 11.52, 40.453688),
    2: (10.94, 6.28, 8.24, 56.076705),
    3: (22.39, 1.45, 7.12, 59.296355),
}


def rows(d5, d13, d23, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (86.687, 1.5, 1.84666),  # 1
        (42.162, 8.7, 1.603112),
        (467.815, 0.15, None),
        (36.727, 6.4, 1.733997),
        (125.386, d5, None),  # 5
        (64.747, 1.2, 1.834807),
        (11.848, 5.34, None),
        (-38.336, 1.0, 1.804),
        (29.098, 0.2, None),
        (21.706, 3.1, 1.84666),  # 10
        (-41.601, 0.6, None),
        (-22.294, 1.0, 1.804),
        (-120.841, d13, None),
        (INF, 0.15, None),
        (37.07, 0.9, 1.805181),  # 15
        (24.498, 3.0, 1.6393),
        (-39.035, 0.2, None),
        (40.272, 3.3, 1.570989),
        (-15.064, 0.9, 1.84666),
        (-36.396, 1.73, None),  # 20
        (-40.584, 2.0, 1.84666),
        (-13.785, 0.9, 1.749497),
        (83.142, d23, None),
        (-132.327, 3.8, 1.48749),
        (-22.027, 0.2, None),  # 25
        (110.113, 4.0, 1.48749),
        (-41.738, 2.38, None),
        (-19.597, 1.4, 1.84666),
        (-33.679, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6462885B2/embodiment-1")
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
