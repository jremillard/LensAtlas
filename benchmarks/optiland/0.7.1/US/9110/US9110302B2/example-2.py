"""Endoscope objective, 9 elements, 1.14 mm, f/6.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.057  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.35, 1.883),  # 1
    (1.143, 0.8, None),
    (INF, 0.4, 1.521),
    (INF, 0.2, None),
    (-3.168, 1.7, 1.58144),  # 5
    (-2.275, 0.3, None),
    (5.612, 0.8, 1.51742),
    (-1.347, 0.3, 1.92286),
    (-2.088, 0.1, None),
    (INF, 0.03, None),  # 10
    (INF, 0.26, None),
    (INF, 0.3, 1.7725),
    (1.355, 0.55, 1.72825),
    (3.429, 0.1, None),
    (INF, 1.7, None),  # 15
    (4.388, 1.2, 1.816),
    (-5.888, 0.01, None),
    (4.441, 1.53, 1.603),
    (-2.32, 0.3, 1.92286),
    (11.964, 0.13, None),  # 20
    (INF, 0.4, 1.523),
    (INF, 0.8, None),
    (INF, 0.75, 1.51633),
    (INF, 0.01, 1.513),
    (INF, 0.65, 1.5051),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9110302B2/example-2")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
