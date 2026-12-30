"""Photographic lens, 10 elements, 100 mm, f/2.8. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (247.45, 20.65, 1.65844),  # 1
    (845.82, 0.41, None),
    (126.3, 5.71, 1.68893),
    (48.283, 16.18, None),
    (135.01, 11.8, 1.68893),  # 5
    (-2725.7, 4.92, None),
    (-717.11, 3.67, 1.7725),
    (53.367, 9.91, None),
    (94.059, 58.05, 1.69895),
    (-188.72, 8.99, None),  # 10
    (878.83, 3.67, 1.61484),
    (123.89, 14.23, 1.7725),
    (-87.013, 4.59, None),
    (-88.33, 4.08, 1.80518),
    (153.87, 3.84, None),  # 15
    (-352.69, 14.16, 1.6968),
    (-79.84, 0.41, None),
    (-502.32, 13.68, 1.6968),
    (-130.1, 154.5, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4291951A/embodiment-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
