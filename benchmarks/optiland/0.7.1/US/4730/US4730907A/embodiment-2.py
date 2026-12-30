"""Zoom lens, 9 elements, 100 to 186.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (62.07, 7.95, 108.1703),
    2: (26.82, 34.53, 106.6108),
    3: (2.74, 66.09, 107.0347),
}


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (104.173, 4.14, 1.694),  # 1
        (45.889, 20.98, None),
        (-135.296, 3.59, 1.697),
        (-210.1786, 0.28, None),
        (57.556, 6.9, 1.74),  # 5
        (70.641, d6, None),
        (67.193, 9.56, 1.62),
        (-256.466, 6.35, None),
        (60.207, 12.61, 1.62),
        (-126.391, 2.72, 1.722),  # 10
        (-1279.487, 2.99, None),
        (-95.4327, 2.7, 1.834),
        (54.758, 5.52, None),
        (-182.709, 5.96, 1.723),
        (-54.119, d15, None),  # 15
        (-86.957, 4.14, 1.501),
        (-87.15, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4730907A/embodiment-2")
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
out["f_g1"] = focal_length(build(table[0:6]))
out["f_g2"] = focal_length(build(table[6:15]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
