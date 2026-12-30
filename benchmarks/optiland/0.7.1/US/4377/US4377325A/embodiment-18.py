"""Zoom lens, 8 elements, 103.45 to 193 mm. Optiland 0.7.1.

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

POSITIONS = {  # d3, d6, d9, d13
    1: (5.595, 42.225, 12.463, 116.957679),
    2: (26.582, 21.238, 33.45, 117.013412),
    3: (40.615, 7.205, 47.483, 116.972565),
}


def rows(d3, d6, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (84.075, 6.2, 1.641),  # 1
        (-170.085, 2.3, 1.61293),
        (190.102, d3, None),
        (-75.21, 2.0, 1.57135),
        (35.178, 4.0, 1.78472),  # 5
        (64.055, d6, None),
        (148.889, 2.2, 1.7285),
        (34.759, 7.5, 1.697),
        (-90.578, d9, None),
        (108.982, 3.0, 1.691),  # 10
        (417.251, 1.97, None),
        (-135.649, 4.2, 1.53172),
        (-368.112, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4377325A/embodiment-18")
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
