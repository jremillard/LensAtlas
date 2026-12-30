"""Zoom lens, 15 elements, 11.32 to 86.34 mm, f/1.25 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.57  # no value depends on it

POSITIONS = {  # d5, d10, d12, d30
    1: (0.8, 31.9801, 3.3199, 8.240328),
    2: (21.1648, 8.7658, 6.1694, 8.203305),
    3: (32.62, 2.5964, 0.8836, 8.128202),
}


def rows(d5, d10, d12, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (172.878, 1.6, 1.84666),  # 1
        (49.172, 8.5, 1.713),
        (-173.378, 0.2, None),
        (40.62, 4.7, 1.713),
        (102.394, d5, None),  # 5
        (44.496, 0.8, 1.7725),
        (14.363, 5.4, None),
        (-18.79, 0.7, 1.6968),
        (18.79, 3.1, 1.84666),
        (-689.451, d10, None),  # 10
        (-21.266, 1.0, 1.6968),
        (-121.802, d12, None),
        (-100.0, 2.7, 1.62299),
        (-36.645, 0.2, None),
        (319.107, 6.2, 1.62299),  # 15
        (-28.021, 2.9, None),
        (44.722, 5.4, 1.713),
        (-88.279, 2.2, None),
        (-31.944, 1.2, 1.84666),
        (-312.122, 0.2, None),  # 20
        (26.234, 3.7, 1.58913),
        (47.437, 13.44, None),
        (51.066, 3.8, 1.48749),
        (-51.066, 0.2, None),
        (27.119, 1.0, 1.834),  # 25
        (11.799, 2.16, None),
        (13.857, 6.2, 1.51644),
        (-107.018, 5.0, None),
        (INF, 5.1, 1.51644),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5061051A/example-2")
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
out["f_g3"] = focal_length(build(table[10:12]))
out["f_g4"] = focal_length(build(table[12:16]))
out["f_g5"] = focal_length(build(table[16:28]))
out["f_g51"] = focal_length(build(table[16:22]))
out["f_g52"] = focal_length(build(table[22:28]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
