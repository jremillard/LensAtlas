"""Zoom lens, 10 elements, 29.01 to 86.85 mm, f/4 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d15, d21
    1: (2.8, 15.37, 3.0, 37.95893),
    2: (17.07, 7.0, 2.36, 50.07283),
    3: (33.75, 1.14, 1.89, 63.824248),
}


def rows(d4, d10, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (77.087, 1.8, 1.84666),  # 1
        (45.464, 0.57, None),
        (49.393, 6.68, 1.804),
        (1766.866, d4, None),
        (50.852, 1.5, 1.60311),  # 5
        (13.832, 6.29, None),
        (-42.755, 1.3, 1.804),
        (28.447, 0.58, None),
        (23.737, 3.07, 1.78472),
        (434.312, d10, None),  # 10
        (INF, 1.0, None),
        (15.164, 3.59, 1.6516),
        (-136.567, 1.62, None),
        (-15.895, 1.5, 1.80518),
        (-90.593, d15, None),  # 15
        (-156.795, 4.5, 1.60342),
        (-15.589, 1.93, None),
        (48.033, 3.82, 1.48749),
        (-37.169, 2.79, None),
        (-11.857, 1.6, 1.834),  # 20
        (-23.68, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6822807B2/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
