"""Zoom lens, 15 elements, 36.1 to 102 mm, f/3.6. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d22, d28
    1: (1.32, 27.38, 3.8, 38.315999),
    2: (16.57, 12.13, 3.25, 47.507698),
    3: (25.29, 3.4, 3.4, 48.416771),
}


def rows(d5, d13, d22, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (99.34, 2.8, 1.80518),  # 1
        (44.722, 9.1, 1.6968),
        (320.498, 0.1, None),
        (60.691, 5.3, 1.757),
        (273.8, d5, None),  # 5
        (626.88, 1.7, 1.83481),
        (25.5, 3.15, None),
        (66.838, 1.5, 1.7725),
        (22.065, 5.15, None),
        (-43.35, 1.3, 1.6968),  # 10
        (685.0, 0.1, None),
        (42.9, 3.3, 1.80518),
        (-110.5, d13, None),
        (30.186, 3.25, 1.8061),
        (145.0, 0.1, None),  # 15
        (26.325, 3.4, 1.6968),
        (119.28, 2.3, None),
        (-73.4, 1.35, 1.80518),
        (57.377, 4.72, None),
        (66.3, 1.25, 1.834),  # 20
        (17.35, 6.0, 1.48749),
        (-51.024, d22, None),
        (-389.5, 4.0, 1.65128),
        (-23.725, 4.46, None),
        (-17.35, 1.7, 1.834),  # 25
        (-77.48, 0.1, None),
        (60.691, 3.55, 1.65844),
        (-180.812, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4576443A/example-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
