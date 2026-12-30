"""Telescope objective, 7 elements. Optiland 0.7.1.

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
    (2120.571, 3.5, 1.74443),  # 1
    (131.6, 9.0, 1.49782),
    (-281.039, 0.5, None),
    (122.96, 7.5, 1.49782),
    (2723.58, 134.954, None),  # 5
    (-135.38, 4.0, 1.72825),
    (-43.874, 2.0, 1.62374),
    (90.1, 27.594, None),
    (99.35, 4.5, 1.51823),
    (-82.48, 2.0, 1.64769),  # 10
    (-310.75, 24.114, None),
    (INF, 57.37, 1.5168),
    (INF, 2.0, None),
    (INF, 107.72, 1.5168),
    (INF, 3.0, None),  # 15
    (INF, 3.0, 1.5168),
    (INF, 31.4, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US8194318B2/example-4")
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
out["f_g1"] = focal_length(build(ROWS[0:5]))
out["f_g2"] = focal_length(build(ROWS[5:8]))
print(json.dumps(out))
