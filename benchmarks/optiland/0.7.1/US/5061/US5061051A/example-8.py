"""Zoom lens, 16 elements, 8.3 to 94.13 mm, f/1.44 to 2.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d10, d13, d31
    1: (1.0, 33.2947, 3.0053, 6.61484),
    2: (23.236, 6.9882, 7.0758, 6.614797),
    3: (33.7, 2.9996, 0.6004, 6.614042),
}


def rows(d5, d10, d13, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (142.695, 1.3, 1.78472),  # 1
        (41.824, 7.7, 1.62299),
        (-138.463, 0.2, None),
        (38.863, 4.1, 1.6935),
        (125.572, d5, None),  # 5
        (58.481, 0.7, 1.7725),
        (13.27, 4.2, None),
        (-16.838, 0.65, 1.6968),
        (16.838, 2.2, 1.84666),
        (328.952, d10, None),  # 10
        (-21.975, 0.75, 1.7725),
        (154.386, 1.45, 1.84666),
        (-154.386, d13, None),
        (-475.822, 2.55, 1.58913),
        (-37.653, 0.2, None),  # 15
        (280.933, 4.3, 1.58913),
        (-26.643, 4.4, None),
        (33.503, 4.2, 1.65844),
        (-76.621, 1.5, None),
        (-30.745, 0.8, 1.84666),  # 20
        (1191.222, 0.2, None),
        (21.148, 3.1, 1.48749),
        (57.193, 13.96, None),
        (53.869, 2.3, 1.48749),
        (-53.869, 0.2, None),  # 25
        (23.992, 0.7, 1.834),
        (9.871, 2.68, None),
        (12.486, 4.0, 1.58913),
        (-101.531, 4.65, None),
        (INF, 5.1, 1.51633),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5061051A/example-8")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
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
