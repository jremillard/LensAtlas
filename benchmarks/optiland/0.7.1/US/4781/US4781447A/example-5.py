"""Zoom lens, 7 elements, 39.1 to 73.7 mm, f/3.6 to 6.8. Optiland 0.7.1.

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

POSITIONS = {  # d7, d11, d13
    1: (12.003, 1.973, 6.971223),
    2: (5.991, 19.185, 6.985997),
    3: (1.611, 42.807, 7.011353),
}


def rows(d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (13.983, 2.3, 1.834),  # 1
        (62.696, 0.71, None),
        (-50.096, 0.8, 1.72342),
        (13.43, 5.2, None),
        (41.101, 0.75, 1.84666),  # 5
        (18.045, 2.87, 1.7725),
        (-23.237, d7, None),
        (-47.178, 3.65, 1.5927),
        (-17.036, 2.46, None),
        (-14.701, 1.35, 1.7725),  # 10
        (223.902, d11, None),
        (5102.044, 7.3, 1.491),
        (-42.558, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4781447A/example-5")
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
