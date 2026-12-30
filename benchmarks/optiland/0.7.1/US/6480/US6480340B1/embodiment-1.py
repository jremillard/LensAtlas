"""Zoom projection lens, 14 elements, 1 to 1.2621 mm, f/1.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d18, d27
    1: (0.29709, 0.81786, 0.16022, 0.26147, 0.1283373),
    2: (0.20199, 0.70037, 0.36905, 0.26522, 0.1283292),
    3: (0.12441, 0.55535, 0.52579, 0.33092, 0.1284836),
}


def rows(d6, d12, d15, d18, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (4.4097, 0.19098, 1.5168),  # 1
        (-4.6434, 0.00592, None),
        (2.8912, 0.05916, 1.58913),
        (0.8018, 0.3665, None),
        (-1.0893, 0.04733, 1.54072),  # 5
        (2.4663, d6, None),
        (-9.3255, 0.13158, 1.71301),
        (-1.4287, 0.15167, None),
        (1.6782, 0.15382, 1.83481),
        (-3.4423, 0.01383, None),  # 10
        (-2.5424, 0.04536, 1.51823),
        (2.7529, d12, None),
        (6.3113, 0.16004, 1.80401),
        (-1.0677, 0.03944, 1.80519),
        (-2.5112, d15, None),  # 15
        (1.2142, 0.1358, 1.78591),
        (-3.7548, 0.03353, 1.6477),
        (0.7941, d18, None),
        (-0.7641, 0.04141, 1.84667),
        (1.5141, 0.25128, 1.62041),  # 20
        (-1.0889, 0.00671, None),
        (3.0799, 0.19114, 1.84667),
        (-1.9771, 0.00592, None),
        (2.5983, 0.08118, 1.78591),
        (8.7038, 0.2, None),  # 25
        (INF, 0.84408, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6480340B1/embodiment-1")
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
out["f_group1"] = None  # this program cannot calculate it
out["f_group2"] = None  # this program cannot calculate it
out["f_group5"] = None  # this program cannot calculate it
print(json.dumps(out))
