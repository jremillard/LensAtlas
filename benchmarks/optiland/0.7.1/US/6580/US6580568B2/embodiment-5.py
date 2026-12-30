"""Telephoto lens, 7 elements, 273 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (100.023, 9.4, 1.48749),  # 1
    (-253.508, 0.5, None),
    (70.468, 9.1, 1.497),
    (2057.722, 1.435, None),
    (-361.236, 3.4, 1.65412),  # 5
    (84.602, 27.866, None),
    (14526.827, 3.1, 1.66998),
    (60.523, 10.153, None),
    (75.331, 5.7, 1.80518),
    (152.136, 27.858, None),  # 10
    (1118.083, 5.4, 1.6485),
    (-86.435, 12.114, None),
    (INF, 22.813, None),
    (-62.331, 2.7, 1.8044),
    (-157.758, 108.473252, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6580568B2/embodiment-5")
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
