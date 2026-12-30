"""Relay lens that steadies the picture, 1.26 times, f/2, table 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 11.315  # of the object

ROWS = [  # radius, thickness, index
    (-127.164, 5.0, 1.83481),  # 1
    (-17.929, 1.35, None),
    (17.608, 6.84, 1.6968),
    (-17.608, 4.0, 1.6398),
    (11.97, 6.0, None),  # 5
    (-8.19, 3.0, 1.68893),
    (260.0, 5.7, 1.618),
    (-14.12, 5.42, None),
    (-139.993, 3.63, 1.804),
    (-28.608, 0.5, None),  # 10
    (INF, 10.0, None),
    (117.0, 5.0, 1.48749),
    (-28.36, 1.5, 1.56883),
    (-65.867, 5.06, None),
    (14.12, 6.5, 1.618),  # 15
    (25.647, 3.0, 1.53172),
    (9.2, 8.04, None),
    (-11.05, 4.0, 1.69895),
    (43.733, 5.7, 1.618),
    (-17.179, 0.1, None),  # 20
    (46.58, 4.29, 1.83481),
    (-46.58, 0.0, None),
    (INF, 3.5, 1.51633),
    (INF, 24.35826, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6069736A/table-6")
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
