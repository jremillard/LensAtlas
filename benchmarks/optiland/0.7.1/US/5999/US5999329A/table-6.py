"""Zoom lens, 6 elements, 6.15 to 17.5 mm, f/4.04 to 6.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 7
EPD = 0.31  # no value depends on it

POSITIONS = {  # d2, d7, d11, d13, d15
    1: (9.933, 1.0, 3.404, 0.5131, 1.0),
    2: (4.4441, 1.3281, 8.5778, 0.5, 1.0),
    3: (1.35, 2.039, 9.5658, 1.8955, 1.0),
}


def rows(d2, d7, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (75.9886, 0.8, 1.713),  # 1
        (5.7141, d2, None),
        (14.8119, 1.2, 1.6228),
        (-8.1694, 0.1, None),
        (3.2454, 1.2, 1.51823),  # 5
        (12.6058, 0.3, None),
        (INF, d7, None),
        (-8.4919, 0.8, 1.79504),
        (2.9679, 1.6, None),
        (-173.2507, 1.4, 1.48749),  # 10
        (-4.3661, d11, None),
        (-211.732, 1.7, 1.62041),
        (-7.8881, d13, None),
        (INF, 3.05, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999329A/table-6")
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
