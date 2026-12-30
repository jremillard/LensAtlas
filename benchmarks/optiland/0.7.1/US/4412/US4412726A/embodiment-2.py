"""Fisheye lens, 9 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (4.774, 0.1299, 1.713),  # 1
    (0.8708, 0.5688, None),
    (1.6372, 0.0938, 1.618),
    (0.8034, 0.3313, None),
    (1.5933, 0.4838, 1.59551),  # 5
    (-0.7261, 0.0969, 1.6228),
    (8.5127, 0.2375, 1.805),
    (INF, 0.0806, None),
    (INF, 0.0938, 1.581),
    (INF, 0.2413, None),  # 10
    (-2.8722, 0.05, 1.59551),
    (1.9923, 0.25, 1.6516),
    (-1.1462, 0.0063, None),
    (3.3004, 0.2919, 1.48749),
    (-0.8687, 0.0913, 1.80518),  # 15
    (-1.7332, 2.285725, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4412726A/embodiment-2")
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
