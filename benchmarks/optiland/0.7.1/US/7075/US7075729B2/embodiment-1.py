"""Projection zoom lens, 9 elements, 22.3 to 26.7 mm, f/2.75 to 3. Optiland 0.7.1.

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

POSITIONS = {  # d8, d17, d20
    1: (18.413, 34.728, 0.483),
    2: (10.287, 39.622, 0.483),
}


def rows(d8, d17, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (81.787, 4.14, 1.56),  # 1
        (700.757, 0.143, None),
        (55.574, 8.204, 1.59),
        (20.466, 4.914, None),
        (94.482, 2.394, 1.71),  # 5
        (20.247, 15.017, None),
        (19.107, 2.033, 1.8),
        (19.996, d8, None),
        (40.252, 3.065, 1.6),
        (-88.087, 13.237, None),  # 10
        (-15.994, 1.978, 1.6),
        (-21.996, 6.932, None),
        (-112.917, 2.553, 1.64),
        (-25.513, 4.615, None),
        (75.213, 4.879, 1.54),  # 15
        (-18.746, 1.139, 1.81),
        (-63.977, d17, None),
        (INF, 3.0, 1.49),
        (INF, 0.483, None),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7075729B2/embodiment-1")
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
