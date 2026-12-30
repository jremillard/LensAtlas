"""Zoom lens, 8 elements, 36 to 68 mm, f/2.88 to 5.26. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9, d11, d15
    1: (6.02, 1.3, 11.62, 8.13),
    2: (4.96, 2.35, 5.27, 21.99),
    3: (3.9, 3.42, 1.0, 39.24),
}


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (23.81, 3.0, 1.62041),  # 1
        (-2284.337, 1.21, None),
        (-25.044, 1.3, 1.713),
        (30.246, d4, None),
        (51.089, 3.03, 1.71736),  # 5
        (-23.059, 0.1, None),
        (42.663, 3.39, 1.5168),
        (-16.47, 1.3, 1.80518),
        (28.516, d9, None),
        (32.458, 3.32, 1.66755),  # 10
        (-32.107, d11, None),
        (-32.53, 2.69, 1.80518),
        (-21.887, 6.45, None),
        (-16.417, 1.5, 1.7725),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787718A/embodiment-3")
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
