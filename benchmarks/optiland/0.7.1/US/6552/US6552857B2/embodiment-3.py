"""Lens with several focus positions, 8 elements, 127.13 to 126.79 mm, f/2.9. Optiland 0.7.1.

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
    1: (14.42, 4.31, 59.523433),
    2: (1.0, 6.58, 70.689336),
}


def rows(d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (90.614, 8.0, 1.5924),  # 1
        (1851.497, 0.1, None),
        (52.05, 8.36, 1.5924),
        (257.017, 1.86, None),
        (539.121, 2.0, 1.63636),  # 5
        (60.628, 18.22, None),
        (-65.698, 3.0, 1.54814),
        (63.348, 6.26, None),
        (-76.996, 3.51, 1.7725),
        (-54.154, 0.1, None),  # 10
        (77.321, 10.08, 1.618),
        (-94.55, d12, None),
        (-141.249, 6.7, 1.7725),
        (-49.614, d14, None),
        (-42.647, 1.9, 1.66672),  # 15
        (-902.75, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6552857B2/embodiment-3")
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
