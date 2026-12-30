"""Zoom lens, 13 elements, 51.5 to 242.5 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d23
    1: (1.18, 36.211, 15.241, 38.97517),
    2: (16.827, 20.564, 8.867, 60.44685),
    3: (37.025, 0.366, 4.523, 83.09749),
}


def rows(d5, d12, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (128.395, 2.5, 1.84666),  # 1
        (68.149, 7.5, 1.48749),
        (-478.561, 0.1, None),
        (61.404, 6.0, 1.51742),
        (1197.293, d5, None),  # 5
        (-2114.022, 1.5, 1.7725),
        (35.576, 5.4, None),
        (-51.14, 1.5, 1.7725),
        (59.878, 2.04, None),
        (60.66, 5.5, 1.78472),  # 10
        (-57.198, 1.5, 1.7724),
        (-713.043, d12, None),
        (147.275, 3.8, 1.64328),
        (-85.306, 0.1, None),
        (37.347, 7.4, 1.48749),  # 15
        (-62.692, 1.5, 1.72825),
        (89.56, d17, None),
        (32.932, 5.27, 1.48749),
        (95.696, 26.39, None),
        (60.343, 6.97, 1.54072),  # 20
        (-126.559, 3.62, None),
        (-24.279, 1.5, 1.804),
        (-72.053, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4789226A/embodiment-2")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
