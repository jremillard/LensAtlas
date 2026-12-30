"""Zoom lens with image stabilization, 9 elements, 36.1 to 55.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d19
    1: (7.4882, 9.4425),
    2: (1.5392, 27.6902),
}


def rows(d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (18.26, 3.3, 1.6516),  # 1
        (800.0, 1.82, None),
        (-42.088, 3.0, 1.79668),
        (12.222, 0.98, None),
        (13.71, 5.9, 1.58267),  # 5
        (2216.284, 0.3, None),
        (INF, 2.0, None),
        (-65.0, 3.0, 1.6228),
        (-9.896, 1.7, 1.86074),
        (-15.299, 0.1, None),  # 10
        (23.067, 1.28, 1.6727),
        (62.243, 1.2, None),
        (INF, d13, None),
        (-36.92, 2.7, 1.79504),
        (-17.224, 1.7, None),  # 15
        (-17.886, 1.2, 1.80384),
        (-36.726, 2.3, None),
        (-14.311, 1.3, 1.79668),
        (-77.53, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5530589A/table-1")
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
