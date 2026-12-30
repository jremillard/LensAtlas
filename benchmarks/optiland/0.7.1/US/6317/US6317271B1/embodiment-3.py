"""Zoom lens, 13 elements, 46 to 88 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19, d25
    1: (38.616, 7.765, 13.715, 45.86),
    2: (16.481, 13.068, 8.413, 51.16),
    3: (1.2, 20.181, 1.3, 58.27),
}


def rows(d6, d13, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (153.59, 1.5, 1.6968),  # 1
        (42.838, 7.552, None),
        (-185.636, 1.5, 1.618),
        (87.994, 0.2, None),
        (62.927, 4.716, 1.80518),  # 5
        (208.882, d6, None),
        (92.567, 5.512, 1.618),
        (-92.567, 0.15, None),
        (44.324, 8.132, 1.48749),
        (-78.953, 1.5, 1.80518),  # 10
        (116.163, 0.686, None),
        (61.655, 6.0, 1.72916),
        (215.213, d13, None),
        (INF, 2.652, None),
        (-57.402, 2.614, 1.80518),  # 15
        (-33.824, 1.3, 1.48749),
        (40.039, 2.632, None),
        (-84.149, 1.3, 1.48749),
        (33145.058, d19, None),
        (121.594, 3.759, 1.72916),  # 20
        (-52.243, 0.15, None),
        (108.045, 4.01, 1.72916),
        (-53.937, 0.683, None),
        (-40.618, 1.5, 1.72151),
        (335.026, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6317271B1/embodiment-3")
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
