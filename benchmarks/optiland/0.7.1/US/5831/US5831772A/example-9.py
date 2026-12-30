"""Zoom lens, 10 elements, 39 to 104.28 mm, f/3.6 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (3.0, 10.43, 7.069411),
    2: (7.39, 4.7, 25.32691),
    3: (14.94, 1.09, 47.792665),
}


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (66.17, 1.5, 1.84666),  # 1
        (39.5, 0.5, None),
        (25.68, 2.5, 1.48749),
        (-541.1, d4, None),
        (INF, 2.0, None),  # 5
        (-15.25, 1.0, 1.48749),
        (16.84, 7.3, 1.56138),
        (-27.57, 3.9, None),
        (-103.35, 1.8, 1.48749),
        (-24.73, 0.12, None),  # 10
        (42.11, 4.9, 1.48749),
        (-14.02, 1.1, 1.84666),
        (-26.27, d13, None),
        (-40.85, 2.9, 1.84666),
        (-19.98, 0.12, None),  # 15
        (-28.65, 1.3, 1.6968),
        (134.83, 5.5, None),
        (-14.91, 1.5, 1.713),
        (-77.88, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5831772A/example-9")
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
