"""Zoom lens, 17 elements, 11.272 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.56  # no value depends on it

ROWS = [  # radius, thickness, index
    (109.993, 2.66, 1.80518),  # 1
    (47.886, 9.95, 1.51633),
    (-154.805, 0.15, None),
    (44.56, 6.66, 1.60311),
    (279.089, 1.05, None),  # 5
    (375.28, 1.23, 1.7725),
    (19.204, 5.06, None),
    (-25.1, 1.1, 1.6968),
    (20.443, 3.25, 1.84666),
    (607.24, 33.85, None),  # 10
    (-187.744, 1.68, 1.4059),
    (INF, 1.32, 1.72),
    (88.691, 1.85, None),
    (INF, 1.0, None),
    (101.857, 2.99, 1.6968),  # 15
    (-67.647, 0.1, None),
    (36.621, 3.88, 1.6968),
    (-88.85, 1.69, None),
    (-35.061, 2.61, 1.84666),
    (-111.316, 0.1, None),  # 20
    (127.344, 4.32, 1.62299),
    (-56.488, 19.23, None),
    (13.294, 3.6, 1.509),
    (INF, 2.49, 1.84666),
    (10.82, 2.37, None),  # 25
    (-4065.417, 2.56, 1.53172),
    (-40.622, 0.1, None),
    (12.561, 5.85, 1.64328),
    (-246.554, 3.35, None),
    (INF, 6.0, 1.51633),  # 30
    (INF, -0.0005361474, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4871240A/embodiment-3-11-mm")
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
