"""Zoom lens, 9 elements, 36 to 68.5 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16
    1: (43.7, 46.265021),
    2: (19.49, 55.284522),
    3: (2.67, 67.210877),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (114.159, 1.98, 1.834),  # 1
        (31.314, 4.83, None),
        (102.955, 1.88, 1.834),
        (38.625, 3.63, None),
        (37.912, 6.0, 1.80518),  # 5
        (159.482, d6, None),
        (63.307, 6.53, 1.7725),
        (-41.316, 1.38, 1.84666),
        (-80.814, 0.1, None),
        (29.594, 3.27, 1.7725),  # 10
        (70.387, 2.49, None),
        (-90.022, 8.02, 1.51633),
        (-68.087, 1.1, 1.6727),
        (24.009, 3.99, None),
        (-161.069, 2.94, 1.6223),  # 15
        (-28.871, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726667A/example-2")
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
