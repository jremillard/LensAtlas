"""Zoom lens, 6 elements, 7.2 to 13.7 mm, f/3.97 to 5.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.36  # no value depends on it

POSITIONS = {  # d3, d9, d13
    1: (20.94619, 3.10407, 3.318857),
    2: (15.35932, 6.82211, 3.31881),
    3: (11.4794, 11.73524, 3.318725),
}


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (61.1207, 2.5, 1.84666),  # 1
        (-49.4275, 1.1, 1.713),
        (9.906, d3, None),
        (INF, 1.8, None),
        (16.9795, 1.7, 1.72916),  # 5
        (-22.6095, 0.2, None),
        (6.3449, 3.0, 1.64),
        (-13.2839, 1.6, 1.801),
        (4.4228, d9, None),
        (14.9972, 2.5, 1.64),  # 10
        (-29.29, 0.5, None),
        (INF, 3.34, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6349002B1/embodiment-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
