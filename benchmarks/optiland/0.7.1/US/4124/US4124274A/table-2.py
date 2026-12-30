"""Front part of a zoom lens with two moving focusing groups, 58.2 to 49.2 mm. Optiland 0.7.1.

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

POSITIONS = {  # d6, d8, d14
    1: (5.64, 10.47, 85.08579),
    2: (15.54, 6.07, 77.12512),
}


def rows(d6, d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (108.18, 2.2, 1.6968),  # 1
        (40.0, 18.35, None),
        (-134.4, 2.2, 1.64),
        (104.56, 0.2, None),
        (63.59, 6.52, 1.7552),  # 5
        (118.37, d6, None),
        (-255.4, 7.41, 1.64),
        (-71.81, d8, None),
        (90.87, 2.0, 1.84666),
        (44.33, 0.25, None),  # 10
        (45.3, 10.7, 1.64),
        (15578.94, 0.2, None),
        (61.73, 8.23, 1.64),
        (-369.63, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4124274A/table-2")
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
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_a"] = focal_length(build(table[0:6]))
out["f_b"] = focal_length(build(table[6:8]))
out["f_c"] = focal_length(build(table[8:14]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
