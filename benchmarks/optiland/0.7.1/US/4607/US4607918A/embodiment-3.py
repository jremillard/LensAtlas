"""Zoom lens, 9 elements, 36 to 67.9 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d18
    1: (51.43, 38.66449),
    2: (1.51, 58.63941),
}


def rows(d6, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (78.69, 2.37, 1.78472),  # 1
        (28.373, 11.3, None),
        (-87.953, 1.71, 1.757),
        (108.05, 1.69, None),
        (59.711, 6.4, 1.7847),  # 5
        (-162.087, d6, None),
        (158.847, 3.7, 1.51633),
        (-117.834, 0.1, None),
        (25.974, 6.82, 1.51633),
        (97.653, 0.1, None),  # 10
        (41.687, 4.5, 1.54072),
        (147.91, 6.61, None),
        (-59.973, 5.62, 1.7847),
        (25.362, 2.88, None),
        (64.385, 7.48, 1.7725),  # 15
        (-25.689, 2.21, None),
        (-21.628, 1.5, 1.71301),
        (-43.593, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4607918A/embodiment-3")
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
out["f_g1"] = focal_length(build(table[0:6]))
out["f_g2"] = focal_length(build(table[6:18]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
