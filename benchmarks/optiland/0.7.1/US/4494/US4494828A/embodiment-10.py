"""Zoom lens, 15 elements, 35.9 to 102.7 mm, f/3.6. Optiland 0.7.1.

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

POSITIONS = {  # d5, d14, d19, d27
    1: (1.0, 14.717, 8.181, 54.33704),
    2: (11.375, 7.985, 4.181, 65.06721),
    3: (20.716, 1.5, 1.681, 74.0489),
}


def rows(d5, d14, d19, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (166.667, 2.0, 1.80518),  # 1
        (53.476, 6.2, 1.691),
        (-876.846, 0.186, None),
        (44.857, 4.8, 1.691),
        (192.5, d5, None),  # 5
        (94.404, 1.5, 1.7545),
        (15.312, 3.6, None),
        (-403.302, 1.5, 1.6968),
        (37.341, 0.5, None),
        (22.52, 3.5, 1.80518),  # 10
        (245.926, 1.6, None),
        (-33.498, 1.0, 1.72),
        (20.0, 3.0, 1.807),
        (74.385, d14, None),
        (92.618, 3.5, 1.58913),  # 15
        (-69.103, 0.15, None),
        (33.553, 3.0, 1.53241),
        (-100.0, 1.5, 1.80518),
        (148.223, d19, None),
        (25.877, 3.556, 1.60565),  # 20
        (122.95, 4.344, None),
        (-54.33, 4.646, 1.80518),
        (30.242, 2.398, None),
        (-217.424, 3.431, 1.56994),
        (-29.136, 0.2, None),  # 25
        (42.629, 4.67, 1.57616),
        (-115.579, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4494828A/embodiment-10")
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
