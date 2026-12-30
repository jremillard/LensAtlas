"""Zoom lens, 13 elements, 46 to 88 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19, d25
    1: (38.722, 7.343, 13.82, 45.408318),
    2: (16.525, 12.688, 8.475, 50.753758),
    3: (1.2, 19.863, 1.3, 57.928787),
}


def rows(d6, d13, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (149.635, 1.5, 1.6968),  # 1
        (42.832, 7.527, None),
        (-187.781, 1.5, 1.618),
        (86.15, 0.2, None),
        (62.452, 4.72, 1.80518),  # 5
        (204.628, d6, None),
        (92.523, 5.5, 1.618),
        (-92.523, 0.15, None),
        (43.774, 8.153, 1.48749),
        (-79.213, 1.5, 1.80518),  # 10
        (114.512, 1.38, None),
        (61.155, 6.0, 1.72916),
        (199.458, d13, None),
        (INF, 2.656, None),
        (-57.453, 2.5, 1.80518),  # 15
        (-33.938, 1.3, 1.48749),
        (40.594, 2.56, None),
        (-91.679, 1.3, 1.48749),
        (1925.707, d19, None),
        (112.455, 3.865, 1.72916),  # 20
        (-51.275, 0.15, None),
        (101.415, 4.029, 1.72916),
        (-58.754, 0.719, None),
        (-41.738, 1.5, 1.71736),
        (227.819, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6317271B1/embodiment-4")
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
