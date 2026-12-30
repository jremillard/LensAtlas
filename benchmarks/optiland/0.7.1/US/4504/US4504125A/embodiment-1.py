"""Zoom lens, 13 elements, 67 to 194 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d23
    1: (1.282, 36.535, 11.431, 41.143),
    2: (23.524, 23.47, 2.256, 41.143),
    3: (36.589, 1.228, 11.431, 41.143),
}


def rows(d5, d12, d15, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (104.584, 2.7, 1.78472),  # 1
        (56.047, 7.2, 1.58913),
        (-3513.726, 0.15, None),
        (84.41, 5.0, 1.51633),
        (-2190.332, d5, None),  # 5
        (-186.863, 1.5, 1.713),
        (23.862, 3.7, 1.80518),
        (34.675, 4.0, None),
        (-59.071, 1.45, 1.7725),
        (123.217, 0.64, None),  # 10
        (71.931, 2.95, 1.80518),
        (-7730.28, d12, None),
        (116.711, 5.84, 1.51633),
        (-31.816, 2.2, 1.78472),
        (-54.816, d15, None),  # 15
        (34.489, 4.62, 1.62012),
        (-2770.959, 1.88, None),
        (-229.365, 1.92, 1.76182),
        (191.998, 45.653, None),
        (-18.906, 1.92, 1.7725),  # 20
        (-41.177, 0.15, None),
        (155.437, 4.6, 1.53172),
        (-48.663, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4504125A/embodiment-1")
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
