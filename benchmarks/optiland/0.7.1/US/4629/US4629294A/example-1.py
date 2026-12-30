"""Zoom lens, 16 elements, 36 to 101.52 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d27, d31
    1: (1.486, 17.339, 8.0, 43.530005),
    2: (14.982, 7.894, 3.95, 55.085648),
    3: (23.671, 1.162, 1.993, 60.67972),
}


def rows(d5, d13, d27, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (126.567, 2.4, 1.80518),  # 1
        (54.048, 8.12, 1.62299),
        (-212.429, 0.1, None),
        (36.051, 3.97, 1.60311),
        (68.695, d5, None),  # 5
        (73.638, 1.3, 1.883),
        (15.05, 4.54, None),
        (-33.082, 1.2, 1.834),
        (62.238, 0.1, None),
        (30.3, 4.43, 1.84666),  # 10
        (-26.31, 1.22, None),
        (-19.835, 1.2, 1.834),
        (-65.13, d13, None),
        (INF, 1.0, None),
        (434.453, 1.83, 1.7725),  # 15
        (-135.149, 0.1, None),
        (49.867, 1.88, 1.713),
        (202.354, 0.1, None),
        (31.388, 6.15, 1.6968),
        (-22.35, 1.54, 1.8061),  # 20
        (210.093, 2.1, None),
        (674.739, 1.79, 1.84666),
        (29.493, 1.2, None),
        (382.767, 1.78, 1.72342),
        (-112.961, 1.87, None),  # 25
        (-172.025, 1.85, 1.72342),
        (-45.51, d27, None),
        (888.558, 3.09, 1.62299),
        (-33.529, 5.58, None),
        (-28.631, 1.4, 1.8061),  # 30
        (-50.991, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4629294A/example-1")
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
