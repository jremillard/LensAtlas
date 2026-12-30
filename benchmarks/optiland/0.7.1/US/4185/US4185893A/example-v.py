"""Zoom lens, 9 elements, 26 to 31 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d8, d18
    1: (8.08, 36.37),
    2: (3.67, 40.739),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (58.394, 2.88, 1.48749),  # 1
        (207.958, 0.1, None),
        (34.288, 1.16, 1.804),
        (12.987, 6.28, None),
        (-107.69, 1.2, 1.6779),  # 5
        (73.301, 5.23, None),
        (22.937, 2.77, 1.80518),
        (31.5, d8, None),
        (76.441, 2.77, 1.8061),
        (-51.242, 0.1, None),  # 10
        (18.113, 2.13, 1.8061),
        (55.678, 2.72, None),
        (-46.641, 4.98, 1.84666),
        (19.433, 1.15, None),
        (-1382.853, 2.23, 1.51823),  # 15
        (-17.26, 0.1, None),
        (-196.186, 1.74, 1.51633),
        (-33.448, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4185893A/example-v")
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
print(json.dumps(out))
