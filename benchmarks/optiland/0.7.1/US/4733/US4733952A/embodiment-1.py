"""Zoom lens, 8 elements, 36 to 68 mm, f/3.4 to 4.7. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14, d16
    1: (21.692, 2.585, 38.920909),
    2: (9.518, 6.339, 44.553195),
    3: (0.656, 11.555, 52.377826),
}


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (32.744, 1.9, 1.6968),  # 1
        (16.94, 7.76, None),
        (-145.408, 1.79, 1.6968),
        (145.408, 0.48, None),
        (23.032, 2.93, 1.76182),  # 5
        (30.477, d6, None),
        (23.243, 3.05, 1.713),
        (INF, 1.99, None),
        (16.693, 2.85, 1.713),
        (31.549, 0.962, None),  # 10
        (-680.0, 2.25, 1.80518),
        (14.507, 2.95, None),
        (85.7, 2.55, 1.68893),
        (-38.821, d14, None),
        (38.993, 2.0, 1.5168),  # 15
        (45.01, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4733952A/embodiment-1")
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
