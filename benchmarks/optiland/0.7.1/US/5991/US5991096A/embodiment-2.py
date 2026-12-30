"""Zoom lens of three single lenses, f = 1 to 5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (0.05, 0.05, 5.2624),
    2: (1.5033, 0.5113, 2.3851),
    3: (1.8152, 1.8152, 1.7321),
    4: (0.6718, 1.8882, 1.8398),
}


def rows(d2, d4, d6):
    """Surfaces 1 to 6: radius, thickness, index."""
    return [
        (3.991673, 0.1, 2.0),  # 1
        (INF, d2, None),
        (-2.126505, 0.1, 2.0),
        (2.126505, d4, None),
        (INF, 0.1, 2.0),  # 5
        (-1.207916, d6, None),  # 6
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5991096A/embodiment-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["group_1"] = None  # this program cannot calculate it
out["group_2"] = None  # this program cannot calculate it
out["group_3"] = None  # this program cannot calculate it
print(json.dumps(out))
