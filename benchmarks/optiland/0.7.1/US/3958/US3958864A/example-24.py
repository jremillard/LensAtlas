"""Camera lens, 9 elements, 1 mm, f/2.7. Optiland 0.7.1.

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
    (1.62159, 0.063046, 1.6068),  # 1
    (0.64757, 0.362879, None),
    (-1.64088, 0.236511, 1.58011),
    (-1.31742, 0.1182, None),
    (1.71672, 0.065687, 1.744),  # 5
    (0.6637, 0.252496, None),
    (1.02061, 0.114153, 1.74065),
    (7.24185, 0.086283, None),
    (1.01327, 0.323684, 1.67899),
    (-1.31283, 0.095864, None),  # 10
    (-0.82499, 0.099192, 1.49124),
    (0.92996, 0.050803, None),
    (-7.45722, 0.037581, 1.80512),
    (0.6739, 0.134041, 1.51009),
    (-0.72708, 0.002135, None),  # 15
    (240.7509, 0.068098, 1.70138),
    (-1.62238, 1.3558, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-24")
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
