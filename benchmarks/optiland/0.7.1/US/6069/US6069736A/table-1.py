"""Zoom lens of a video camera at one setting, 12 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.6  # no value depends on it

ROWS = [  # radius, thickness, index
    (150.76, 2.8, 1.80518),  # 1
    (87.61, 14.5, 1.618),
    (-685.601, 0.2, None),
    (92.459, 8.0, 1.497),
    (247.372, 2.0, None),  # 5
    (345.6, 2.0, 1.618),
    (51.954, 4.8, None),
    (INF, 6.0, 1.84666),
    (-76.291, 2.0, 1.72),
    (-152.991, 2.0, None),  # 10
    (-65.5, 1.8, 1.72916),
    (82.0, 63.375, None),
    (-68.0, 1.6, 1.61772),
    (17.416, 2.9, 1.80518),
    (35.459, 41.425, None),  # 15
    (INF, 0.5, 1.51633),
    (INF, 1.0, None),
    (INF, 3.0, None),
    (123.0, 3.5, 1.804),
    (-123.0, 0.1, None),  # 20
    (99.0, 3.3, 1.6968),
    (-1154.546, 0.1, None),
    (61.697, 7.0, 1.48749),
    (-51.212, 1.5, 1.80518),
    (200.755, 0.1, None),  # 25
    (26.525, 4.8, 1.497),
    (61.254, 13.3, None),
    (20.675, 2.4, 1.7495),
    (14.0, 11.0, None),
    (27.915, 3.7, 1.51633),  # 30
    (-98.79, 19.82, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6069736A/table-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
