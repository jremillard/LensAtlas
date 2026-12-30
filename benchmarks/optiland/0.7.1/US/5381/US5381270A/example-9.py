"""Zoom lens, 8 elements, 36 to 68 mm, f/3.95 to 7.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (8.3, 10.920207),
    2: (5.45, 22.163313),
    3: (3.5, 36.683494),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (13.604, 2.07, 1.54072),  # 1
        (18.349, 1.73, None),
        (-15.305, 0.8, 1.7725),
        (-63.272, 3.48, None),
        (29.483, 0.8, 1.84666),  # 5
        (9.73, 3.14, 1.5927),
        (-35.517, 0.2, None),
        (23.645, 2.84, 1.5168),
        (-19.913, d9, None),
        (751.802, 3.6, 1.8061),  # 10
        (-12.21, 0.2, None),
        (-12.558, 1.2, 1.7725),
        (80.248, 3.71, None),
        (-10.051, 1.3, 1.834),
        (-32.232, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5381270A/example-9")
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
