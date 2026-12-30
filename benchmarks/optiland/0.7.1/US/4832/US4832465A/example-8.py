"""Zoom copying lens, 188 mm F/6.7, magnification 0.64 to 1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (11.36, 392.722),
    2: (3.0, 338.793),
    3: (16.65, 239.157),
}


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (40.371, 9.06, 1.7),  # 1
        (122.344, 3.87, None),
        (-166.426, 2.0, 1.64769),
        (42.272, 13.17, None),
        (136.773, 5.25, 1.65844),  # 5
        (-80.755, d6, None),
        (368.379, 5.64, 1.64769),
        (-103.379, 2.66, None),
        (-89.348, 1.5, 1.62004),
        (145.566, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4832465A/example-8")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
out["f_first"] = focal_length(build(table[0:6]))
out["f_second"] = focal_length(build(table[6:10]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
