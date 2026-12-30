"""Telephoto lens with inner focusing, II, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.043  # no value depends on it

POSITIONS = {  # d10, d14, d16
    1: (0.1517, 0.0913, 0.3465845),
    2: (0.2254, 0.0176, 0.335448),
}


def rows(d10, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (0.3708, 0.0497, 1.48749),  # 1
        (-0.5589, 0.028, None),
        (-0.4576, 0.0126, 1.72342),
        (1.5258, 0.0024, None),
        (0.2533, 0.0339, 1.48749),  # 5
        (3.9656, 0.0524, None),
        (0.1501, 0.0152, 1.58913),
        (0.1992, 0.0025, None),
        (0.1975, 0.005, 1.58913),
        (0.1183, d10, None),  # 10
        (0.463, 0.0106, 1.7552),
        (1.3026, 0.0025, None),
        (1.4362, 0.0071, 1.66755),
        (0.1964, d14, None),
        (0.2269, 0.0126, 1.7552),  # 15
        (0.2853, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4240703A/example-ii")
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
print(json.dumps(out))
