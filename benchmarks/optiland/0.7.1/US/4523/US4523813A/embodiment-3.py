"""Zoom lens, 9 elements, 36 to 67.9 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # d6, d17
    1: (55.037, 44.910133),
    2: (0.95, 64.460687),
}


def rows(d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (84.606, 2.4, 1.72),  # 1
        (28.958, 10.3, None),
        (-99.294, 1.5, 1.713),
        (77.358, 2.5, None),
        (57.182, 6.0, 1.8044),  # 5
        (-202.633, d6, None),
        (89.584, 4.0, 1.62041),
        (-199.0, 0.1, None),
        (34.003, 4.0, 1.617),
        (94.166, 5.0, None),  # 10
        (40.259, 7.5, 1.62041),
        (-50.0, 1.36, 1.757),
        (109.866, 2.51, None),
        (-197.478, 1.3, 1.7552),
        (25.877, 4.5, None),  # 15
        (800.289, 4.83, 1.7859),
        (-40.588, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4523813A/embodiment-3")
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
print(json.dumps(out))
