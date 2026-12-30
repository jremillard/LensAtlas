"""Telephoto lens, 11 elements, 98.4309 to 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d14, d19
    1: (14.2136, 3.3715, 17.8557, 33.66863),
    2: (15.7089, 4.1971, 14.7113, 34.49544),
    3: (20.3641, 4.1971, 9.2309, 35.32784),
}


def rows(d8, d11, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (67.6668, 7.835, 1.60311),  # 1
        (-249.6781, 0.2019, None),
        (46.155, 6.3918, 1.497),
        (201.1326, 3.0928, None),
        (-397.5636, 3.0928, 1.64769),  # 5
        (42.9978, 2.8864, None),
        (66.2145, 4.9485, 1.497),
        (3864.6596, d8, None),
        (-109.1493, 3.5876, 1.70154),
        (-46.535, 2.8866, 1.49831),  # 10
        (111.3747, d11, None),
        (437.191, 3.5052, 1.58144),
        (-56.9916, 2.4742, 1.49831),
        (30.3915, d14, None),
        (98.7285, 3.0928, 1.7725),  # 15
        (-36.9204, 1.2368, None),
        (-34.1713, 1.2371, 1.60342),
        (27.4803, 3.0928, 1.734),
        (-239.0432, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4457595A/embodiment-4")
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
out["fg5"] = focal_length(build(table[8:11]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
