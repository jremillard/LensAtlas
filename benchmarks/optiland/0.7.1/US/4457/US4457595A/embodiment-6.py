"""Telephoto lens, 11 elements, 97.4664 to 100 mm. Optiland 0.7.1.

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
    1: (14.2136, 3.3715, 18.4734, 33.04868),
    2: (15.2907, 4.1963, 15.0454, 34.57851),
    3: (20.2491, 3.3715, 10.5827, 34.90318),
}


def rows(d8, d11, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (72.7504, 7.6289, 1.60311),  # 1
        (-245.9035, 0.2019, None),
        (47.2477, 6.3918, 1.497),
        (189.6996, 3.0928, None),
        (-370.9012, 3.0928, 1.64769),  # 5
        (46.0426, 2.8865, None),
        (61.6026, 5.1546, 1.497),
        (-657.3048, d8, None),
        (-100.7518, 3.5876, 1.58144),
        (-38.1598, 2.8866, 1.49831),  # 10
        (64.6174, d11, None),
        (496.334, 3.5052, 1.7725),
        (-47.8045, 2.4742, 1.49831),
        (31.0905, d14, None),
        (68.4992, 3.299, 1.7725),  # 15
        (-58.7903, 1.2368, None),
        (-55.9273, 1.2371, 1.60342),
        (29.0038, 2.8866, 1.6968),
        (-708.7012, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4457595A/embodiment-6")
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
