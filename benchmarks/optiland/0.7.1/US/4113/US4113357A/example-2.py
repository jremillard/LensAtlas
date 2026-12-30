"""Camera lens, 7 elements, 100 mm, f/5.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d13
    1: (16.614, 2.888, 40.19624),
    2: (17.947, 1.555, 40.19624),
}


def rows(d6, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (30.557, 2.25, 1.50032),  # 1
        (-67.507, 0.05, None),
        (27.078, 2.417, 1.50032),
        (-85.4, 0.417, None),
        (-64.585, 0.667, 1.7495),  # 5
        (65.816, d6, None),
        (-31.899, 1.083, 1.69895),
        (-10.884, 0.333, 1.60311),
        (56.259, 0.667, None),
        (-182.572, 0.5, 1.6968),  # 10
        (18.67, d11, None),
        (-49.985, 0.833, 1.50032),
        (-14.37, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4113357A/example-2")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f"] = focal_length(lens)
out["f_a"] = focal_length(build(table[0:6]))
out["f_b"] = focal_length(build(table[6:11]))
out["f_c"] = focal_length(build(table[11:13]))
print(json.dumps(out))
