"""Zoom lens, 10 elements, 80.005 to 196.012 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7, d10, d17
    1: (3.5, 18.954, 30.498, 77.19),
    2: (31.745, 4.5, 16.707, 77.19),
    3: (44.184, 7.268, 1.5, 77.19),
}


def rows(d5, d7, d10, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (77.754, 3.5, 1.785),  # 1
        (51.376, 8.0, 1.517),
        (-420.433, 0.35, None),
        (134.035, 4.0, 1.517),
        (259.541, d5, None),  # 5
        (-177.941, 2.8, 1.517),
        (77.435, d7, None),
        (-57.296, 4.5, 1.762),
        (-21.372, 1.8, 1.694),
        (123.126, d10, None),  # 10
        (31.323, 8.5, 1.569),
        (-21.549, 1.5, 1.785),
        (-112.601, 13.013, None),
        (350.487, 5.446, 1.785),
        (-34.561, 6.956, None),  # 15
        (-21.836, 1.5, 1.785),
        (-74.15, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4394072A/table-v")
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
