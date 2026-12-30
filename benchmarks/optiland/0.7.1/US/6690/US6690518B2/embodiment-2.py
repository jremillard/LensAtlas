"""Telescope objective with camera attachment, 1000 mm, f/12.5, embodiment 2. Optiland 0.7.1.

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
    (178.4, 16.7, 1.497),  # 1
    (-198.4, 2.4, None),
    (-198.4, 6.0, 1.67003),
    (-1583.3, 218.8, None),
    (-171.7, 2.6, 1.5168),  # 5
    (-243.9, 78.0, None),
    (INF, 47.6, 1.5168),
    (INF, 7.0, None),
    (INF, 53.6, 1.5168),
    (INF, 70.75, None),  # 10
    (26.766, 5.56, 1.6968),
    (-86.0, 14.29, None),
    (10.194, 3.0, 1.51633),
    (10.968, 10.18, None),
    (-6.515, 2.75, 1.801),  # 15
    (14.98, 5.25, 1.6968),
    (-11.525, 3.13, None),
    (-157.605, 3.45, 1.7725),
    (-19.38, 101.85, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6690518B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["fo"] = focal_length(build(ROWS[0:10]))
out["fa"] = focal_length(build(ROWS[10:19]))
out["m"] = None  # this program cannot calculate it
print(json.dumps(out))
