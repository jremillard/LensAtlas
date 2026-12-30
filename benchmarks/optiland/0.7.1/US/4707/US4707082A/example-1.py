"""Zoom copying lens, 135.4 mm F/8, magnification 0.64 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d12, d14
    1: (6.301, 6.297, 195.3),
    2: (3.333, 3.0, 258.134),
    3: (10.6, 11.074, 339.5),
}


def rows(d2, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-64.416, 3.0, 1.62299),  # 1
        (-138.849, d2, None),
        (22.71, 3.861, 1.62299),
        (34.29, 0.727, None),
        (71.747, 1.2, 1.60342),  # 5
        (22.266, 3.009, None),
        (41.545, 3.991, 1.67003),
        (-41.545, 3.009, None),
        (-22.266, 1.2, 1.60342),
        (-71.747, 0.727, None),  # 10
        (-34.29, 3.861, 1.62299),
        (-22.71, d12, None),
        (138.849, 3.0, 1.62299),
        (64.416, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4707082A/example-1")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_1"] = None  # this program cannot calculate it
out["total"] = None  # this program cannot calculate it
out["bf_2"] = None  # this program cannot calculate it
out["bf_3"] = None  # this program cannot calculate it
print(json.dumps(out))
