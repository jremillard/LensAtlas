"""Zoom projection lens for a liquid crystal projector, 10 elements, focal length 0.997 to 1.38. Optiland 0.7.1.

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
    1: (0.296, 0.323, 0.073, -1.19771e-05),
    2: (0.158, 0.332, 0.358, -0.001807478),
    3: (0.04, 0.337, 0.699, -0.01061991),
}


def rows(d8, d10, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (1.07, 0.058, 1.80518),  # 1
        (0.593, 0.058, None),
        (1.931, 0.058, 1.68893),
        (0.587, 0.304, None),
        (-1.602, 0.058, 1.51823),  # 5
        (0.76, 0.0, None),
        (0.76, 0.097, 1.84666),
        (INF, d8, None),
        (2.012, 0.075, 1.70154),
        (-1.566, d10, None),  # 10
        (-0.678, 0.044, 1.69895),
        (-1.584, 0.262, None),
        (-2.213, 0.047, 1.80518),
        (1.567, 0.0, None),
        (1.567, 0.115, 1.5168),  # 15
        (-0.772, 0.003, None),
        (4.436, 0.076, 1.65844),
        (-1.549, d18, None),
        (INF, 0.58, 1.51633),
        (INF, 1.832, None),  # 20
        (1.016, 0.098, 1.5168),
        (INF, 0.084, None),
        (INF, 0.017, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5867326A/table-iii")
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
