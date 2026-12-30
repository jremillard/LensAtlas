"""Zoom projection lens for a liquid crystal projector, 10 elements, focal length 0.996 to 1.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d10, d18, d24
    1: (0.376, 0.42, 0.073, -8.8738e-06),
    2: (0.196, 0.438, 0.372, -0.001984793),
    3: (0.042, 0.447, 0.722, -0.004503454),
}


def rows(d8, d10, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (1.873, 0.058, 1.80518),  # 1
        (0.771, 0.092, None),
        (-1.9, 0.051, 1.6727),
        (0.867, 0.252, None),
        (-17.564, 0.065, 1.51823),  # 5
        (1.003, 0.0, None),
        (1.003, 0.119, 1.84666),
        (-6.336, d8, None),
        (2.623, 0.09, 1.70154),
        (-1.918, d10, None),  # 10
        (-0.805, 0.049, 1.80518),
        (-1.189, 0.375, None),
        (-2.665, 0.052, 1.80518),
        (1.701, 0.0, None),
        (1.701, 0.142, 1.51633),  # 15
        (-0.958, 0.003, None),
        (3.967, 0.072, 1.65844),
        (-2.287, d18, None),
        (INF, 0.727, 1.51633),
        (INF, 1.835, None),  # 20
        (1.018, 0.098, 1.5168),
        (INF, 0.084, None),
        (INF, 0.017, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5867326A/table-v")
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
out["f_group1"] = focal_length(build(table[0:8]))
out["f_group2"] = focal_length(build(table[8:10]))
out["f_group3"] = focal_length(build(table[10:18]))
out["f_group4"] = focal_length(build(table[20:22]))
print(json.dumps(out))
