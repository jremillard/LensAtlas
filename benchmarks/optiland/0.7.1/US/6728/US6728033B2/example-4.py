"""Telephoto lens, 11 elements, 134.45 mm, f/2.9. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (62.44, 7.0, 1.60311),  # 1
    (-481.91, 0.2, None),
    (53.62, 6.5, 1.60311),
    (-630.77, 1.5, None),
    (-274.49, 2.0, 1.80518),  # 5
    (85.53, 20.0, None),
    (80.43, 3.0, 1.60342),
    (289.23, 1.5, 1.7725),
    (36.78, 13.0, None),
    (68.99, 3.5, 1.76182),  # 10
    (-42.67, 1.3, 1.60311),
    (29.1, 3.0, None),
    (-53.18, 1.3, 1.7725),
    (220.2, 3.0, None),
    (91.48, 3.5, 1.7725),  # 15
    (-89.23, 0.2, None),
    (57.57, 6.0, 1.60311),
    (-34.49, 1.5, 1.80518),
    (-182.92, 50.342208, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6728033B2/example-4")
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
