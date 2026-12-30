"""Zoom lens, 16 elements, 82 to 196 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d7, d14, d19, d29
    1: (11.5139, 1.6984, 3.6412, 25.2971, 18.0721, 55.6961),
    2: (11.5139, 1.6984, 40.2998, 2.5552, 4.1555, 55.6961),
}


def rows(d2, d5, d7, d14, d19, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (117.268, 9.0, 1.49782),  # 1
        (-643.622, d2, None),
        (71.219, 3.3, 1.80458),
        (53.757, 11.7, 1.49782),
        (491.514, d5, None),  # 5
        (745.764, 3.4, 1.54814),
        (159.019, d7, None),
        (-230.64, 2.0, 1.64),
        (47.918, 5.2, None),
        (-105.257, 2.0, 1.64),  # 10
        (40.244, 5.6, 1.7847),
        (-1287.518, 2.5, None),
        (-70.164, 2.5, 1.64),
        (413.078, d14, None),
        (INF, 3.8, 1.51835),  # 15
        (-104.401, 0.2, None),
        (121.691, 7.8, 1.51835),
        (-42.048, 2.3, 1.80458),
        (-87.164, d19, None),
        (33.945, 7.0, 1.49782),  # 20
        (97.35, 0.2, None),
        (48.499, 5.0, 1.53996),
        (75.978, 1.5, None),
        (66.019, 3.0, 1.80458),
        (37.366, 17.3, None),  # 25
        (67.118, 5.7, 1.62588),
        (-70.087, 4.46, None),
        (-31.519, 3.0, 1.79668),
        (-97.559, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5309284A/embodiment-2")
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
