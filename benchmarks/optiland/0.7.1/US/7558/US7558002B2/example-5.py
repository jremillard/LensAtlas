"""Zoom projection lens, 14 elements, focal length 1 to 1.33, f/1.63 to 2.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d14, d16, d23, d27
    1: (1.006, 0.095, 0.758, 0.017, 0.012, -0.002274476),
    2: (0.576, 0.328, 0.373, 0.277, 0.332, -0.002060085),
}


def rows(d6, d11, d14, d16, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (2.169, 0.268, 1.713),  # 1
        (11.849, 0.01, None),
        (2.256, 0.069, 1.618),
        (0.883, 0.398, None),
        (-3.086, 0.054, 1.6968),  # 5
        (1.715, d6, None),
        (-10.242, 0.058, 1.84666),
        (1.275, 0.364, 1.68893),
        (-3.122, 0.007, None),
        (1.825, 0.238, 1.7725),  # 10
        (-5.172, d11, None),
        (0.969, 0.073, 1.83481),
        (0.674, 0.239, 1.62004),
        (0.869, d14, None),
        (2.701, 0.111, 1.7725),  # 15
        (-5.311, d16, None),
        (2.574, 0.037, 1.48749),
        (0.988, 0.252, None),
        (-0.745, 0.046, 1.78472),
        (2.449, 0.301, 1.497),  # 20
        (-1.198, 0.01, None),
        (23.665, 0.293, 1.618),
        (-1.35, d23, None),
        (2.106, 0.237, 1.83481),
        (-11.936, 0.395, None),  # 25
        (INF, 1.058, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7558002B2/example-5")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
