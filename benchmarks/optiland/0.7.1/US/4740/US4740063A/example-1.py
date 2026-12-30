"""Zoom lens, 11 elements, 82.3 to 195 mm, f/4.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d14, d20
    1: (4.61, 30.9, 12.77, 57.458935),
    2: (39.0, 1.59, 7.7, 57.33647),
}


def rows(d6, d11, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (72.95, 5.79, 1.51633),  # 1
        (355.189, 0.1, None),
        (80.578, 2.3, 1.80518),
        (49.7, 1.35, None),
        (53.0, 7.19, 1.51633),  # 5
        (1942.416, d6, None),
        (-101.2, 1.7, 1.60311),
        (44.7, 3.58, None),
        (-75.438, 1.5, 1.60311),
        (34.82, 3.8, 1.80518),  # 10
        (140.793, d11, None),
        (81.685, 6.71, 1.48749),
        (-28.98, 1.6, 1.80518),
        (-46.5, d14, None),
        (32.725, 5.64, 1.48749),  # 15
        (65.243, 29.41, None),
        (88.2, 3.19, 1.5231),
        (727.416, 9.24, None),
        (-23.5, 1.9, 1.54072),
        (-38.823, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4740063A/example-1")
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
