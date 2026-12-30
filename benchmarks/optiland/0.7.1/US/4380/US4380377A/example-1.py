"""Zoom lens, 12 elements, 70.55 to 205.31 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d21
    1: (0.5, 34.12, 18.62, 42.685467),
    2: (32.54, 17.63, 3.07, 42.675778),
    3: (43.86, 0.68, 8.7, 42.662497),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (144.296, 2.8, 1.80518),  # 1
        (67.895, 6.6, 1.61272),
        (-4571.825, 0.2, None),
        (94.482, 4.7, 1.61272),
        (26667.449, d5, None),  # 5
        (464.312, 1.5, 1.713),
        (40.285, 4.2, None),
        (-45.202, 1.5, 1.713),
        (44.784, 3.4, 1.84666),
        (-3270.421, d10, None),  # 10
        (108.4, 5.8, 1.51633),
        (-32.441, 1.5, 1.7552),
        (-56.83, d13, None),
        (36.187, 4.5, 1.61272),
        (797.679, 1.95, None),  # 15
        (-213.357, 2.0, 1.80518),
        (570.712, 47.33, None),
        (-19.993, 2.0, 1.8061),
        (-42.359, 0.3, None),
        (172.917, 3.5, 1.59551),  # 20
        (-61.717, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4380377A/example-1")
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
