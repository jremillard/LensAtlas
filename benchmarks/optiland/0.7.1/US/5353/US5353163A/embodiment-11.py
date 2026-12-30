"""Zoom lens, 8 elements, 24.7 to 47 mm, f/4.01 to 7.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (12.7137, 5.857453),
    2: (6.9873, 19.737034),
    3: (3.4812, 35.909177),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (16.304, 1.4, 1.6968),  # 1
        (8.307, 7.78, None),
        (18.085, 3.0, 1.60342),
        (-38.197, 1.5, None),
        (-17.064, 4.21, 1.79631),  # 5
        (14.089, 3.5, 1.5186),
        (-14.116, 0.2, None),
        (73.36, 2.5, 1.5186),
        (-15.127, d9, None),
        (-187.63, 4.0, 1.717),  # 10
        (-17.504, 0.5, None),
        (-19.518, 1.3, 1.7481),
        (119.152, 6.0, None),
        (-12.112, 1.2, 1.713),
        (-27.416, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353163A/embodiment-11")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
