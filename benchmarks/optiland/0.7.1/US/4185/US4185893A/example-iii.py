"""Zoom lens, 8 elements, 33.181 to 39.1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (14.8, 37.073),
    2: (6.74, 40.776),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (47.4, 1.5, 1.8061),  # 1
        (19.38, 5.75, None),
        (-423.0, 1.5, 1.62041),
        (91.64, 2.4, None),
        (28.5, 2.47, 1.80518),  # 5
        (49.138, d6, None),
        (74.8, 3.1, 1.7725),
        (-51.555, 0.1, None),
        (20.0, 2.79, 1.686),
        (61.864, 2.95, None),  # 10
        (-59.77, 5.67, 1.80518),
        (21.083, 4.15, None),
        (-49.477, 2.0, 1.6516),
        (-24.406, 0.69, None),
        (-123.305, 2.55, 1.58913),  # 15
        (-28.909, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4185893A/example-iii")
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
