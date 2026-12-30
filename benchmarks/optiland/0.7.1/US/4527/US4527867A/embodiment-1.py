"""Zoom lens, 16 elements, 28.8 to 97 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d7, d14, d19, d24, d27
    1: (38.244, 3.483, 13.686, 0.769, 41.9235),
    2: (13.878, 13.045, 8.905, 5.551, 41.93192),
    3: (1.032, 27.185, 1.835, 12.62, 41.93401),
}


def rows(d7, d14, d19, d24, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (134.892, 4.4, 1.5168),  # 1
        (-452.755, 0.1, None),
        (131.827, 2.0, 1.713),
        (38.599, 7.24, None),
        (-148.116, 3.47, 1.84666),  # 5
        (-56.656, 1.5, 1.755),
        (78.269, d7, None),
        (86.994, 4.43, 1.6968),
        (-41.1, 1.1, 1.84666),
        (-136.98, 0.1, None),  # 10
        (138.499, 3.22, 1.5168),
        (-68.497, 0.1, None),
        (27.471, 3.8, 1.5168),
        (74.306, d14, None),
        (94.094, 1.0, 1.5168),  # 15
        (42.714, 1.9, None),
        (-32.495, 1.0, 1.6968),
        (19.594, 2.06, 1.80518),
        (48.43, d19, None),
        (INF, 3.92, 1.744),  # 20
        (-29.14, 0.1, None),
        (70.894, 7.5, 1.58913),
        (-21.126, 1.1, 1.80518),
        (INF, d24, None),
        (265.754, 1.2, 1.713),  # 25
        (54.449, 3.4, 1.68893),
        (-302.512, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4527867A/embodiment-1")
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
