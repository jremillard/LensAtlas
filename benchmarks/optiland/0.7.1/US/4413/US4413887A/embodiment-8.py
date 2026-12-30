"""Zoom lens, 8 elements, 28.09 to 47.5 mm. Optiland 0.7.1.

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

POSITIONS = {  # d8, d16
    1: (23.43, 37.70218),
    2: (0.4, 51.9373),
}


def rows(d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (137.314, 3.86, 1.48749),  # 1
        (-222.0, 0.1, None),
        (311.605, 1.25, 1.691),
        (18.385, 8.57, None),
        (-67.036, 1.65, 1.691),  # 5
        (65.522, 1.12, None),
        (39.146, 5.1, 1.79952),
        (-175.987, d8, None),
        (46.836, 6.87, 1.62299),
        (-71.855, 0.1, None),  # 10
        (19.837, 3.14, 1.62299),
        (46.162, 4.31, None),
        (-77.407, 6.94, 1.78472),
        (19.549, 1.0, None),
        (52.302, 3.23, 1.72342),  # 15
        (-33.197, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4413887A/embodiment-8")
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
out["f_F"] = focal_length(build(table[0:8]))
out["f_R"] = focal_length(build(table[8:16]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
