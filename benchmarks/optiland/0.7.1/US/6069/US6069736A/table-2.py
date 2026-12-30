"""Relay lens that steadies the picture, 1.25 times, f/2, table 2. Optiland 0.7.1.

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
DISTANCE = 17.999  # of the object

ROWS = [  # radius, thickness, index
    (-83.104, 6.0, 1.7725),  # 1
    (-22.421, 1.685, None),
    (18.093, 5.828, 1.713),
    (-96.384, 4.38, None),
    (-25.186, 3.5, 1.84666),  # 5
    (18.778, 14.307, None),
    (-188.045, 6.3, 1.734),
    (-26.489, 2.0, None),
    (33.111, 7.875, 1.734),
    (235.056, 17.884, None),  # 10
    (-23.472, 4.375, 1.84666),
    (31.483, 5.475, None),
    (120.48, 7.285, 1.713),
    (-22.616, 2.106, None),
    (28.026, 7.5, 1.7725),  # 15
    (103.88, 5.0, None),
    (INF, 3.5, 1.51633),
    (INF, 15.18996, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6069736A/table-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
