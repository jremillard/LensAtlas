"""Zoom lens, 11 elements, 39.5 to 136 mm, f/4 to 10.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20
    1: (3.808, 9.395, 8.502),
    2: (9.423, 3.78, 30.074),
    3: (12.203, 1.0, 59.006),
}


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-25.509, 1.5, 1.84666),  # 1
        (-49.004, 0.15, None),
        (-64.874, 3.6, 1.497),
        (-24.98, 0.15, None),
        (29.518, 3.7, 1.497),  # 5
        (-116.064, d6, None),
        (-29.79, 1.0, 1.7725),
        (12.022, 3.0, 1.74077),
        (-176.144, 9.75, None),
        (47.826, 2.65, 1.497),  # 10
        (-80.926, 0.15, None),
        (44.171, 4.25, 1.51728),
        (-10.227, 1.2, 1.84666),
        (-16.557, d14, None),
        (-44.973, 3.21, 1.80518),  # 15
        (-16.78, 0.15, None),
        (-23.23, 1.2, 1.7725),
        (93.346, 4.9, None),
        (-11.412, 1.5, 1.7725),
        (-43.98, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5566026A/table-3")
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
