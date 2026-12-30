"""Zoom lens, 10 elements, 36 to 68 mm, f/4.53 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d19
    1: (13.518, 25.417465),
    2: (7.429, 34.243082),
    3: (3.012, 46.33566),
}


def rows(d6, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (480.22, 1.59, 1.834),  # 1
        (17.453, 2.64, None),
        (89.603, 1.51, 1.72916),
        (42.116, 1.13, None),
        (24.114, 2.56, 1.84666),  # 5
        (72.59, d6, None),
        (INF, 1.0, None),
        (36.923, 3.52, 1.51821),
        (-17.83, 1.5, 1.834),
        (-34.207, 0.2, None),  # 10
        (12.41, 3.34, 1.497),
        (63.59, 1.88, None),
        (-35.05, 1.5, 1.834),
        (15.499, 3.75, 1.54814),
        (-25.812, 1.58, None),  # 15
        (76.607, 2.5, 1.57501),
        (-29.509, 8.1, None),
        (-9.525, 1.51, 1.72916),
        (-32.602, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5339195A/example-2")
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
