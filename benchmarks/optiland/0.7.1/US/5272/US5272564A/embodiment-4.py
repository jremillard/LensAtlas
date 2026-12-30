"""Zoom lens, 14 elements, 100 to 300 mm, f/4.5. Optiland 0.7.1.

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
    1: (4.191, 42.079, 24.134, 64.601426),
    2: (44.17, 23.541, 2.694, 64.600772),
    3: (57.496, 5.003, 7.905, 64.600628),
}


def rows(d8, d13, d16, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (103.0, 11.0, 1.48749),  # 1
        (-270.0, 2.0, 1.72),
        (-582.514, 12.789, None),
        (79.0, 3.0, 1.80454),
        (52.4, 11.7, 1.49782),  # 5
        (809.107, 1.576, None),
        (5500.0, 3.5, 1.80411),
        (231.031, d8, None),
        (-807.0, 2.5, 1.65844),
        (46.0, 9.5, None),  # 10
        (-54.0, 2.5, 1.6968),
        (60.0, 3.5, 1.86074),
        (-1522.939, d13, None),
        (145.0, 5.8, 1.5186),
        (-35.6, 2.8, 1.80384),  # 15
        (-60.585, d16, None),
        (52.4, 5.0, 1.49782),
        (-310.389, 8.0, None),
        (-330.0, 3.0, 1.7552),
        (409.882, 44.0, None),  # 20
        (122.5, 4.0, 1.54814),
        (-257.72, 4.3, None),
        (-37.8, 3.0, 1.51823),
        (-95.302, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5272564A/embodiment-4")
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
