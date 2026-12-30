"""Zoom lens, 14 elements, 5.97 to 56.3 mm, f/1.2 to 1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d11, d13, d31
    1: (0.8, 16.84, 7.42, 5.117858),
    2: (19.39, 4.87, 0.8, 5.113864),
}


def rows(d5, d11, d13, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (54.276, 1.5, 1.80518),  # 1
        (25.791, 9.7, 1.60311),
        (INF, 0.1, None),
        (26.671, 5.0, 1.7725),
        (95.465, d5, None),  # 5
        (47.529, 1.2, 1.804),
        (7.254, 4.3, None),
        (-17.826, 1.2, 1.7725),
        (26.926, 0.1, None),
        (17.025, 2.2, 1.84666),  # 10
        (-91.044, d11, None),
        (-19.197, 1.2, 1.6968),
        (INF, d13, None),
        (INF, 0.5, 1.51633),
        (INF, 3.8, None),  # 15
        (27.652, 5.8, 1.65844),
        (-24.904, 0.1, None),
        (20.248, 4.0, 1.51633),
        (-99.164, 1.75, None),
        (-18.242, 1.2, 1.84666),  # 20
        (INF, 0.1, None),
        (12.195, 5.1, 1.51633),
        (-97.894, 2.57, None),
        (40.709, 1.2, 1.7859),
        (7.554, 1.4, None),  # 25
        (15.613, 2.2, 1.48749),
        (-104.358, 0.1, None),
        (10.405, 2.8, 1.48749),
        (INF, 1.0, None),
        (INF, 4.7, 1.49782),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5282089A/example-2")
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
