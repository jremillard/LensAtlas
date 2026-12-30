"""Zoom lens, 16 elements, 8.3 to 94.08 mm, f/1.44 to 2.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.42  # no value depends on it

POSITIONS = {  # d5, d10, d13, d31
    1: (1.0, 33.3014, 2.9986, 6.617185),
    2: (22.964, 6.8767, 7.4593, 6.618394),
    3: (33.3, 3.4002, 0.5998, 6.624583),
}


def rows(d5, d10, d13, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (138.57, 1.3, 1.80518),  # 1
        (41.517, 8.0, 1.62299),
        (-131.769, 0.2, None),
        (37.273, 4.4, 1.65844),
        (124.65, d5, None),  # 5
        (56.351, 0.7, 1.7725),
        (13.185, 4.2, None),
        (-16.461, 0.65, 1.6968),
        (16.461, 2.2, 1.84666),
        (269.363, d10, None),  # 10
        (-23.237, 0.75, 1.7725),
        (160.01, 1.45, 1.84666),
        (-160.01, d13, None),
        (-769.025, 2.55, 1.58913),
        (-36.663, 0.2, None),  # 15
        (347.762, 4.3, 1.58913),
        (-28.187, 5.0, None),
        (34.057, 4.2, 1.65844),
        (-69.952, 1.5, None),
        (-31.209, 0.8, 1.84666),  # 20
        (501.526, 0.2, None),
        (20.878, 3.1, 1.48749),
        (61.252, 13.65, None),
        (57.783, 2.3, 1.48749),
        (-57.783, 0.2, None),  # 25
        (23.755, 0.7, 1.834),
        (9.886, 3.11, None),
        (12.874, 4.0, 1.58913),
        (-73.984, 4.32, None),
        (INF, 5.1, 1.51633),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5061051A/example-9")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_g1"] = focal_length(build(table[0:5]))
out["f_g2"] = focal_length(build(table[5:10]))
out["f_g3"] = focal_length(build(table[10:13]))
out["f_g4"] = focal_length(build(table[13:17]))
out["f_g5"] = focal_length(build(table[17:29]))
out["f_g51"] = focal_length(build(table[17:23]))
out["f_g52"] = focal_length(build(table[23:29]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
