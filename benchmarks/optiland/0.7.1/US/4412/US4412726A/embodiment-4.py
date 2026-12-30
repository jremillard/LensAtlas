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
    (4.4368, 0.1299, 1.713),  # 1
    (0.7709, 0.5688, None),
    (1.3528, 0.0938, 1.618),
    (0.7734, 0.3313, None),
    (1.3673, 0.3588, 1.59551),  # 5
    (-0.7178, 0.0625, 1.6228),
    (8.6559, 0.2375, 1.805),
    (14.0377, 0.0806, None),
    (INF, 0.0938, 1.581),
    (INF, 0.1875, None),  # 10
    (-2.838, 0.05, 1.59551),
    (1.9923, 0.2188, 1.6516),
    (-1.0701, 0.0063, None),
    (3.5704, 0.2188, 1.48749),
    (-0.8001, 0.0625, 1.80518),  # 15
    (-1.6272, 2.261287, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4412726A/embodiment-4")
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
