"""Fisheye lens, 10 elements, 2.85 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.14  # no value depends on it

ROWS = [  # radius, thickness, index
    (31.31, 1.8, 1.51633),  # 1
    (15.526, 4.02, None),
    (22.415, 1.2, 1.7725),
    (10.053, 3.61, None),
    (19.896, 1.0, 1.7725),  # 5
    (7.774, 3.5, None),
    (144.158, 6.19, 1.69895),
    (-8.933, 1.01, 1.72916),
    (9.121, 0.89, None),
    (21.24, 5.66, 1.7552),  # 10
    (-21.24, 7.66, None),
    (-195.23, 2.44, 1.84666),
    (10.609, 3.98, 1.72916),
    (-17.468, 0.1, None),
    (27.07, 3.35, 1.48749),  # 15
    (-27.07, 0.14, None),
    (13.117, 3.68, 1.48749),
    (-962.47, 8.95, None),
    (INF, 1.75, 1.51633),
    (INF, -0.0022, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7173776B2/embodiment-3")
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[17:-1])
print(json.dumps(out))
