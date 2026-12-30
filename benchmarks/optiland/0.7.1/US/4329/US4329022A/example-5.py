"""Zoom lens, 11 elements, 100 to 198 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d10, d22
    1: (143.84, 130.796491),
    2: (61.03, 162.647788),
    3: (3.51, 206.360267),
}


def rows(d10, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (711.279, 22.07, 1.6668),  # 1
        (-3737.096, 0.44, None),
        (794.133, 9.93, 1.72342),
        (114.294, 42.89, None),
        (1230.661, 17.26, 1.60323),  # 5
        (-366.423, 1.29, None),
        (-1178.951, 7.78, 1.7725),
        (131.815, 32.26, None),
        (154.446, 22.66, 1.6727),
        (448.812, d10, None),  # 10
        (212.245, 8.19, 1.51633),
        (-5424.395, 0.4, None),
        (113.742, 27.18, 1.51633),
        (879.355, 0.43, None),
        (95.464, 15.08, 1.51633),  # 15
        (798.145, 13.37, None),
        (-426.774, 21.9, 1.71736),
        (64.919, 13.79, None),
        (-820.318, 8.63, 1.62041),
        (-143.238, 0.43, None),  # 20
        (163.177, 8.63, 1.62374),
        (437.844, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4329022A/example-5")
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
