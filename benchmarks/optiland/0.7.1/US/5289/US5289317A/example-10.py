"""Zoom lens, 10 elements, 36.22 to 101.94 mm, f/2.9 to 6.8. Optiland 0.7.1.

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

POSITIONS = {  # d4, d14, d20
    1: (19.2, 8.2, 11.40607),
    2: (9.11, 2.66, 33.26047),
    3: (0.74, 0.69, 59.67562),
}


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-80.18, 1.7, 1.6968),  # 1
        (24.36, 2.88, None),
        (29.0, 3.76, 1.68893),
        (127.96, d4, None),
        (48.25, 2.98, 1.51633),  # 5
        (-60.51, 0.2, None),
        (22.94, 6.8, 1.58267),
        (-23.54, 2.09, 1.84666),
        (117.47, 1.57, None),
        (INF, 2.63, None),  # 10
        (44.19, 1.2, 1.834),
        (20.7, 1.42, None),
        (50.37, 3.79, 1.64769),
        (-31.99, d14, None),
        (246.66, 3.72, 1.62004),  # 15
        (-24.28, 2.08, None),
        (-22.3, 1.2, 1.744),
        (69.07, 4.94, None),
        (-16.6, 1.5, 1.62299),
        (-28.5, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5289317A/example-10")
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
