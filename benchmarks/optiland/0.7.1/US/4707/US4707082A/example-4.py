"""Zoom copying lens, 136 mm F/8, magnification 0.64 to 2. Optiland 0.7.1.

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
    1: (9.442, 10.157, 189.0),
    2: (3.0, 3.0, 255.904),
    3: (18.894, 20.659, 327.7),
}


def rows(d2, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-87.366, 3.0, 1.70154),  # 1
        (-138.841, d2, None),
        (31.604, 4.441, 1.6968),
        (63.302, 2.151, None),
        (257.538, 1.334, 1.59551),  # 5
        (30.099, 4.402, None),
        (64.386, 3.024, 1.744),
        (-64.386, 4.402, None),
        (-30.099, 1.334, 1.59551),
        (-257.538, 2.151, None),  # 10
        (-63.302, 4.441, 1.6968),
        (-31.604, d12, None),
        (138.841, 3.0, 1.70154),
        (87.366, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4707082A/example-4")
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
