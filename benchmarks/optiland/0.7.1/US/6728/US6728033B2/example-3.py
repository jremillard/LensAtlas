"""Telephoto lens, 12 elements, 134.4 mm, f/2.9. Optiland 0.7.1.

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
    (73.37, 7.5, 1.51633),  # 1
    (-222.89, 0.2, None),
    (61.87, 6.0, 1.51633),
    (909.3, 1.5, None),
    (-315.45, 2.0, 1.80518),  # 5
    (91.94, 0.2, None),
    (61.86, 4.5, 1.51633),
    (354.65, 20.0, None),
    (236.29, 3.0, 1.80518),
    (-72.5, 1.5, 1.7725),  # 10
    (43.0, 13.0, None),
    (235.58, 3.5, 1.76182),
    (-36.42, 1.3, 1.51742),
    (68.66, 1.5, None),
    (-91.17, 1.3, 1.7725),  # 15
    (46.32, 3.0, None),
    (124.54, 3.0, 1.7725),
    (-105.77, 0.2, None),
    (53.64, 5.5, 1.7725),
    (-33.65, 1.3, 1.80518),  # 20
    (500.8, 50.296705, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6728033B2/example-3")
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
