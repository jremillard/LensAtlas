"""Lens with several focus positions, 9 elements, 123.03 to 104.87 mm, f/4 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d17
    1: (INF, 2.5, 76.03517),
    2: (169.4631, 49.75, 91.78272),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (65.353, 5.41, 1.7859),  # 1
        (176.02, 4.02, None),
        (31.062, 6.23, 1.618),
        (63.828, 2.1, 1.54072),
        (19.647, 16.97, None),  # 5
        (-1007.822, 3.67, 1.48749),
        (-42.408, 2.76, None),
        (-23.979, 3.55, 1.64769),
        (-697.904, 8.3, 1.734),
        (-28.071, 1.5, None),  # 10
        (INF, d11, None),
        (246.75, 2.1, 1.7725),
        (53.994, 2.84, None),
        (6417.361, 2.3, 1.6779),
        (179.504, 16.32, None),  # 15
        (99.063, 5.0, 1.7859),
        (-448.262, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6091903A/embodiment-1")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
