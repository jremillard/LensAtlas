"""Zoom lens, 17 elements, 9.533 to 53.067 mm, f/1.28 to 1.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 0.48  # no value depends on it

POSITIONS = {  # d6, d11, d13, d30
    1: (1.8, 28.89, 1.9, 8.78),
    2: (27.72, 3.58, 1.64, 8.735),
}


def rows(d6, d11, d13, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (83.572, 1.773, 1.80575),  # 1
        (41.943, 0.421, None),
        (45.154, 6.359, 1.58867),
        (-1744.713, 0.101, None),
        (35.989, 6.007, 1.58876),  # 5
        (340.671, d6, None),
        (113.711, 0.927, 1.58946),
        (13.304, 4.59, None),
        (-20.221, 0.992, 1.69689),
        (17.723, 2.989, 1.80546),  # 10
        (450.398, d11, None),
        (-21.232, 0.948, 1.60312),
        (-70.944, d13, None),
        (113.777, 3.927, 1.71292),
        (-26.415, 4.985, None),  # 15
        (34.378, 3.936, 1.71272),
        (-55.061, 1.364, None),
        (-23.07, 1.02, 1.8052),
        (-169.207, 13.23, None),
        (77.934, 3.785, 1.51679),  # 20
        (-27.003, 0.28, None),
        (24.624, 4.996, 1.51695),
        (-38.639, 1.85, None),
        (-23.493, 1.035, 1.84692),
        (-61.252, 0.92, None),  # 25
        (INF, 1.352, 1.5444),
        (INF, 1.646, 1.5168),
        (INF, 0.527, 1.5444),
        (INF, 2.638, 1.5444),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760957A/embodiment-2")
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
