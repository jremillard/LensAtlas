"""Printing zoom lens, 7 elements, 144.29 to 169.66 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d13
    1: (400.32, 8.513, 217.0873),
    2: (437.66, 22.42, 165.6876),
    3: (447.97, 33.844, 144.3741),
}


def rows(d4, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (61.422, 4.5, 1.62004),  # 1
        (112.367, 2.1, None),
        (-149.846, 2.0, 1.51742),
        (91.878, d4, None),
        (57.138, 5.0, 1.7352),  # 5
        (-465.376, 11.88, None),
        (43.294, 6.0, 1.62299),
        (-56.918, 1.5, 1.71736),
        (36.294, 31.71, None),
        (-27.792, 2.0, 1.58904),  # 10
        (-55.843, 1.0, None),
        (-97.712, 6.5, 1.72825),
        (-44.518, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353161A/embodiment-3")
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
lens = build(table, distance=distance)
out["im_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["im_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["im_3"] = focus(lens)
print(json.dumps(out))
