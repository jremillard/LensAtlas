"""Zoom lens, 10 elements, 36 to 68 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d19
    1: (46.6, 39.65457),
    2: (0.4, 56.87484),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (98.38, 1.5, 1.65128),  # 1
        (31.0, 4.0, None),
        (68.274, 1.6, 1.6968),
        (35.7, 2.6, None),
        (63.36, 1.6, 1.79631),  # 5
        (54.8, 2.5, None),
        (35.21, 4.0, 1.79504),
        (73.869, d8, None),
        (39.2, 4.1, 1.62041),
        (-131.135, 2.6, None),  # 10
        (22.305, 6.05, 1.62041),
        (-170.0, 1.25, 1.62588),
        (82.75, 1.1, None),
        (-111.578, 5.35, 1.79886),
        (19.3, 3.05, None),  # 15
        (-44.728, 3.9, 1.62041),
        (-23.5, 0.1, None),
        (36.254, 1.95, 1.66755),
        (61.695, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4380375A/embodiment-2")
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
