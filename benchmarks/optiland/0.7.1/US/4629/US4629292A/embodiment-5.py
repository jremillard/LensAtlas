"""Zoom lens, 12 elements, 71.7 to 204 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (2.38, 33.118, 13.654, 58.318),
    2: (25.521, 21.431, 2.2, 58.318),
    3: (39.24, 1.718, 8.194, 58.318),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (154.293, 2.5, 1.76182),  # 1
        (65.116, 6.5, 1.58913),
        (-1522.571, 0.2, None),
        (80.244, 5.0, 1.58913),
        (-5708.864, d5, None),  # 5
        (-333.96, 3.6, 1.84666),
        (-39.227, 1.5, 1.713),
        (51.211, 3.8, None),
        (-44.78, 1.5, 1.6968),
        (282.575, d10, None),  # 10
        (118.323, 6.1, 1.56883),
        (-30.924, 1.5, 1.7552),
        (-58.869, d13, None),
        (34.097, 6.16, 1.56883),
        (337.322, 7.9, None),  # 15
        (-110.854, 2.05, 1.80518),
        (172.807, 17.46, None),
        (115.539, 5.14, 1.58144),
        (-51.306, 9.97, None),
        (-24.684, 2.05, 1.713),  # 20
        (-52.917, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4629292A/embodiment-5")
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
out["f_g2"] = focal_length(build(table[13:21]))
out["f_g3"] = focal_length(build(table[13:17]))
out["f_g4"] = focal_length(build(table[17:21]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
