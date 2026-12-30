"""Projection lens, 14 elements, 15.98 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (32.325, 1.2, 1.834),  # 1
    (15.076, 5.5, None),
    (-169.279, 2.47, 1.80518),
    (-38.056, 0.2, None),
    (231394.363, 1.2, 1.7725),  # 5
    (15.501, 4.83, None),
    (-33.059, 1.4, 1.80518),
    (18.494, 7.75, 1.7495),
    (-32.396, 0.6, None),
    (185.517, 3.87, 1.80518),  # 10
    (-43.625, 2.88, None),
    (-22.063, 3.63, 1.48749),
    (-17.956, 26.98, None),
    (-49.144, 4.0, 1.5168),
    (-18.736, 1.83, None),  # 15
    (-15.306, 1.0, 1.8061),
    (21.679, 6.29, 1.60342),
    (-27.234, 0.2, None),
    (43.767, 6.57, 1.497),
    (-22.619, 0.2, None),  # 20
    (40.18, 1.2, 1.834),
    (15.932, 7.47, 1.48749),
    (-137.785, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (INF, 3.0, 1.48745),
    (INF, 0.6276995, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7672065B2/table-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
