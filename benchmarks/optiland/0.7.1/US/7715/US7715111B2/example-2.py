"""Zoom projection lens, 15 elements, focal length 1 to 1.921. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d17, d19, d26, d30
    1: (0.891, 0.134, 0.621, 0.065, 0.005, 0.002730039),
    2: (0.063, 0.241, 0.371, 0.364, 0.678, 0.002662605),
}


def rows(d8, d13, d17, d19, d26, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (2.02, 0.157, 1.801),  # 1
        (14.565, 0.152, None),
        (2.121, 0.053, 1.4875),
        (1.188, 0.131, None),
        (-26.25, 0.04, 1.4875),  # 5
        (0.868, 0.198, None),
        (-1.633, 0.036, 1.5317),
        (10.043, d8, None),
        (1.892, 0.054, 1.8052),
        (1.002, 0.161, 1.497),  # 10
        (-1.968, 0.003, None),
        (0.938, 0.082, 1.7995),
        (2.05, d13, None),
        (0.922, 0.108, 1.5163),
        (INF, 0.018, None),  # 15
        (INF, 0.029, 1.4875),
        (0.663, d17, None),
        (0.887, 0.071, 1.5891),
        (-16.482, d19, None),
        (-6.062, 0.025, 1.6398),  # 20
        (0.766, 0.131, None),
        (-0.461, 0.029, 1.6477),
        (1.552, 0.193, 1.497),
        (-0.594, 0.003, None),
        (2.425, 0.107, 1.8),  # 25
        (-2.425, d26, None),
        (2.037, 0.099, 1.7859),
        (-5.577, 0.28, None),
        (INF, 0.732, 1.5163),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7715111B2/example-2")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
