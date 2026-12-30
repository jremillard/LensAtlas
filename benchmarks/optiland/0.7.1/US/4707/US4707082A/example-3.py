"""Zoom copying lens, 135.3 mm F/8, magnification 0.64 to 2. Optiland 0.7.1.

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
    1: (6.861, 7.623, 191.5),
    2: (3.0, 3.333, 255.226),
    3: (12.469, 13.853, 334.0),
}


def rows(d2, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-70.16, 3.0, 1.51633),  # 1
        (-168.593, d2, None),
        (26.79, 4.42, 1.57135),
        (43.621, 2.24, None),
        (113.0, 1.2, 1.60342),  # 5
        (26.47, 2.98, None),
        (45.985, 3.52, 1.72),
        (-45.985, 2.98, None),
        (-26.47, 1.2, 1.60342),
        (-113.0, 2.24, None),  # 10
        (-43.621, 4.42, 1.57135),
        (-26.79, d12, None),
        (168.593, 3.0, 1.51633),
        (70.16, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4707082A/example-3")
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
