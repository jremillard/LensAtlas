"""Zoom lens, 13 elements, 44.3 to 84.5 mm, f/2.4. Optiland 0.7.1.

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
    1: (41.711, 3.328, 9.832, 40.177053),
    2: (15.672, 7.854, 5.307, 47.100841),
    3: (1.2, 11.86, 1.3, 55.687971),
}


def rows(d6, d13, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (152.134, 1.5, 1.72916),  # 1
        (43.956, 7.368, None),
        (-205.247, 1.5, 1.618),
        (87.05, 0.2, None),
        (62.085, 4.716, 1.80518),  # 5
        (188.288, d6, None),
        (75.309, 6.747, 1.618),
        (-93.631, 0.15, None),
        (44.055, 9.669, 1.48749),
        (-64.97, 1.5, 1.80518),  # 10
        (111.79, 5.098, None),
        (55.165, 6.0, 1.804),
        (154.812, d13, None),
        (INF, 2.586, None),
        (-80.675, 4.0, 1.80518),  # 15
        (-35.953, 1.3, 1.48749),
        (35.953, 4.111, None),
        (-49.865, 1.3, 1.48749),
        (1734.924, d19, None),
        (149.026, 3.802, 1.72916),  # 20
        (-51.575, 0.15, None),
        (95.263, 4.957, 1.72916),
        (-50.939, 0.797, None),
        (-37.612, 1.5, 1.76182),
        (-1151.998, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6317271B1/embodiment-5")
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
