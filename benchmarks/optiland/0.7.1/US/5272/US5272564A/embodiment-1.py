"""Zoom lens, 14 elements, 100 to 300.004 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d16, d24
    1: (2.856, 39.978, 21.067, 65.811621),
    2: (41.059, 20.579, 2.263, 65.812037),
    3: (53.794, 1.179, 8.928, 65.812539),
}


def rows(d8, d13, d16, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (104.2, 9.0, 1.49782),  # 1
        (2254.65, 11.777, None),
        (79.9, 3.0, 1.80384),
        (51.5, 14.3, 1.49782),
        (-10499.426, 1.276, None),  # 5
        (1900.0, 3.0, 1.7481),
        (146.0, 3.2, 1.69895),
        (238.479, d8, None),
        (-600.0, 2.5, 1.6516),
        (46.3, 9.0, None),  # 10
        (-54.999, 2.5, 1.6935),
        (58.147, 3.5, 1.86074),
        (-6531.374, d13, None),
        (130.0, 6.0, 1.5186),
        (-35.3, 2.8, 1.80384),  # 15
        (-61.483, d16, None),
        (52.85, 5.0, 1.49782),
        (-325.65, 9.0, None),
        (-710.0, 3.0, 1.80518),
        (286.699, 40.0, None),  # 20
        (137.0, 4.0, 1.54814),
        (-218.675, 4.3, None),
        (-36.4, 3.0, 1.51835),
        (-82.412, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5272564A/embodiment-1")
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
