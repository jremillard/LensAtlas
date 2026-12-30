"""Zoom lens, 7 elements, 5.6 to 21 mm, f/3.01 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (21.24, 3.87, 4.76, 0.501504),
    2: (3.41, 18.96, 3.87, 0.502309),
    3: (1.98, 23.22, 3.62, 0.491799),
}


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (39.307, 1.7, 1.6935),  # 1
        (5.346, 3.04, None),
        (8.995, 1.85, 1.84666),
        (13.65, d4, None),
        (INF, 0.7, None),  # 5
        (14.756, 2.15, 1.712995),
        (-57.854, 0.1, None),
        (6.551, 2.45, 1.603112),
        (-15.543, 1.65, 1.8061),
        (5.411, 1.62, None),  # 10
        (44.972, 1.6, 1.772499),
        (-22.392, d12, None),
        (19.832, 1.6, 1.517417),
        (-35.146, d14, None),
        (INF, 0.81, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7289275B2/example-9")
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
