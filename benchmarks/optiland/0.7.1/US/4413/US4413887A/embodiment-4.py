"""Zoom lens, 8 elements, 28.09 to 48.06 mm. Optiland 0.7.1.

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
    1: (23.36, 37.43114),
    2: (0.54, 50.72103),
}


def rows(d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (119.467, 3.0, 1.51825),  # 1
        (-1146.097, 0.1, None),
        (183.494, 1.48, 1.73234),
        (19.785, 6.91, None),
        (-118.63, 1.43, 1.64254),  # 5
        (46.661, 2.42, None),
        (37.163, 3.9, 1.81077),
        (-1947.67, d8, None),
        (37.763, 9.18, 1.73234),
        (-96.398, 0.4, None),  # 10
        (26.13, 2.69, 1.6177),
        (-515.202, 2.39, None),
        (-39.463, 7.33, 1.79177),
        (22.145, 2.1, None),
        (-279.593, 3.14, 1.67133),  # 15
        (-20.941, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4413887A/embodiment-4")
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
