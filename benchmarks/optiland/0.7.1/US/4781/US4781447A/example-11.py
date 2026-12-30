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
    1: (11.539, 1.763, 7.561993),
    2: (5.795, 19.272, 7.556743),
    3: (1.608, 43.302, 7.556097),
}


def rows(d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (13.382, 2.03, 1.8061),  # 1
        (41.925, 0.6, None),
        (-54.444, 0.8, 1.58144),
        (12.619, 5.31, None),
        (42.655, 2.61, 1.7725),  # 5
        (-14.377, 0.75, 1.84666),
        (-25.981, d7, None),
        (-46.768, 3.1, 1.72825),
        (-17.868, 2.355, None),
        (-14.581, 1.33, 1.8061),  # 10
        (172.015, d11, None),
        (167.694, 8.05, 1.491),
        (-48.93, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4781447A/example-11")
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
