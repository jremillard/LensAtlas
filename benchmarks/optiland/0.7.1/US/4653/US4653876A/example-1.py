"""Macro lens, 8 elements, 100 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d9, d15
    1: (INF, 7.85, 37.907195),
    2: (147.337618, 64.46, 37.909059),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (INF, 5.0, 1.8061),  # 1
        (-131.03, 0.1, None),
        (32.996, 6.74, 1.691),
        (102.824, 6.66, None),
        (-99.32, 2.0, 1.69895),  # 5
        (30.282, 13.2, None),
        (189.195, 3.0, 1.5927),
        (37.149, 7.8, 1.67003),
        (-46.681, d9, None),
        (2379.272, 5.0, 1.6393),  # 10
        (-50.723, 6.02, None),
        (-39.034, 2.3, 1.79952),
        (60.801, 5.93, None),
        (48.573, 5.13, 1.5927),
        (382.221, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4653876A/example-1")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
print(json.dumps(out))
