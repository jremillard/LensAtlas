"""Lens with several focus positions, 8 elements, 126.15 to 125.39 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d14, d16
    1: (20.13, 2.53, 58.978015),
    2: (2.95, 4.62, 74.063218),
}


def rows(d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (78.531, 7.72, 1.5924),  # 1
        (2457.373, 0.1, None),
        (60.091, 5.95, 1.5924),
        (165.043, 2.99, None),
        (698.849, 3.2, 1.63636),  # 5
        (64.917, 22.84, None),
        (-51.602, 1.9, 1.54814),
        (67.739, 4.5, None),
        (-69.838, 3.04, 1.7725),
        (-49.943, 0.1, None),  # 10
        (71.916, 8.0, 1.618),
        (-71.916, d12, None),
        (-148.994, 5.56, 1.7725),
        (-42.854, d14, None),
        (-37.56, 1.9, 1.66672),  # 15
        (-1024.286, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6552857B2/embodiment-8")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
