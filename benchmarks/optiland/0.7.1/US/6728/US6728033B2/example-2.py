"""Telephoto lens, 11 elements, 134.33 mm, f/2.9. Optiland 0.7.1.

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
    (72.34, 7.0, 1.51633),  # 1
    (-2378.61, 0.2, None),
    (61.33, 6.0, 1.51633),
    (345.87, 0.2, None),
    (62.48, 7.0, 1.51633),  # 5
    (-381.13, 2.0, 1.80518),
    (78.31, 20.0, None),
    (358.77, 3.0, 1.80518),
    (-55.17, 1.3, 1.7725),
    (43.22, 13.0, None),  # 10
    (-72.44, 2.5, 1.76182),
    (-41.42, 2.0, None),
    (-55.26, 1.2, 1.7725),
    (47.27, 5.0, None),
    (104.24, 3.0, 1.7725),  # 15
    (-115.9, 0.2, None),
    (59.56, 5.0, 1.7725),
    (-61.25, 1.4, 1.80518),
    (817.71, 50.139868, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6728033B2/example-2")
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
