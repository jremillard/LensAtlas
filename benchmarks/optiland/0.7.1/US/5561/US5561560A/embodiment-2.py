"""Zoom lens, 20 elements, 14.01 to 168.1 mm, f/1.59 to 1.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 25
EPD = 0.7  # no value depends on it

POSITIONS = {  # d8, d15, d22, d24, d37
    1: (4.514, 114.725, 2.5, 3.494, 49.96728),
    2: (21.087, 91.306, 5.283, 7.557, 49.96988),
    3: (42.752, 57.455, 6.573, 18.453, 49.97958),
    4: (63.494, 24.882, 2.5, 34.357, 49.9905),
    5: (68.574, 11.398, 2.5, 42.761, 49.99305),
    6: (70.888, 4.087, 2.5, 47.757, 49.99524),
}


def rows(d8, d15, d22, d24, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (1386.2, 4.0, 1.80518),  # 1
        (140.28, 5.0, None),
        (151.28, 20.5, 1.5924),
        (-1605.3, 0.2, None),
        (191.1, 16.3, 1.6968),  # 5
        (-999.99, 0.2, None),
        (129.93, 9.4, 1.713),
        (409.06, d8, None),
        (321.75, 1.5, 1.713),
        (53.347, 8.5, None),  # 10
        (-82.829, 1.5, 1.713),
        (69.351, 6.8, None),
        (-66.853, 1.5, 1.6968),
        (57.022, 8.3, 1.80518),
        (-170.02, d15, None),  # 15
        (-292.46, 4.5, 1.62299),
        (-98.975, 0.2, None),
        (2649.5, 2.0, 1.80518),
        (62.132, 10.5, 1.62299),
        (-137.14, 0.2, None),  # 20
        (99.771, 7.5, 1.62299),
        (-819.17, d22, None),
        (275.45, 6.3, 1.5924),
        (-151.64, d24, None),
        (INF, 6.5, None),  # 25
        (-53.921, 2.0, 1.80235),
        (20.864, 9.0, 1.80518),
        (-1019.6, 2.0, 1.7335),
        (312.2, 31.0, None),
        (-58.732, 2.0, 1.84666),  # 30
        (60.26, 1.0, None),
        (62.802, 11.5, 1.48749),
        (-30.031, 0.2, None),
        (105.83, 6.5, 1.51633),
        (-94.96, 0.2, None),  # 35
        (46.24, 6.0, 1.51633),
        (235.34, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5561560A/embodiment-2")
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
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
print(json.dumps(out))
