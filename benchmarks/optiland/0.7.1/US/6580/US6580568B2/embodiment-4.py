"""Telephoto lens, 7 elements, 292.5 mm, f/4.6. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (108.293, 9.8, 1.48749),  # 1
    (-249.108, 0.5, None),
    (76.908, 9.2, 1.497),
    (4205.713, 1.496, None),
    (-352.773, 3.5, 1.65412),  # 5
    (93.82, 32.767, None),
    (2620.507, 3.2, 1.66998),
    (61.255, 9.822, None),
    (74.668, 5.8, 1.80518),
    (147.781, 29.148, None),  # 10
    (INF, 1.6, None),
    (4057.146, 5.4, 1.6485),
    (-88.389, 36.205, None),
    (-64.909, 2.9, 1.8044),
    (-157.044, 114.432573, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6580568B2/embodiment-4")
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
