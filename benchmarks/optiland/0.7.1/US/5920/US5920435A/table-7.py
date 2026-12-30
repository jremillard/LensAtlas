"""Zoom lens, 18 elements, 72.05 to 174.6 mm, f/4.45 to 5.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d17, d22, d33
    1: (2.7, 43.91, 50.619568),
    2: (10.73027, 26.44398, 60.054995),
    3: (20.52761, 2.65425, 74.047165),
}


def rows(d17, d22, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (89.0624, 2.5, 1.7847),  # 1
        (44.3511, 3.6, None),
        (78.0116, 8.2, 1.80458),
        (-138.0643, 0.1, None),
        (206.1362, 1.8, 1.64),  # 5
        (43.1948, 10.1, None),
        (-49.195, 1.8, 1.80384),
        (-267.1119, 0.1, None),
        (80.6103, 3.7, 1.74),
        (246.9456, 2.63, None),  # 10
        (84.8796, 4.5, 1.77278),
        (-280.3481, 0.1, None),
        (101.6075, 1.8, 1.74),
        (34.993, 7.6, 1.49782),
        (-238.623, 0.1, None),  # 15
        (72.6182, 3.5, 1.64),
        (185.8599, d17, None),
        (-1893.6103, 1.4, 1.77278),
        (30.249, 3.9, 1.80458),
        (99.9829, 1.8, None),  # 20
        (-89.5, 1.4, 1.6968),
        (89.5, d22, None),
        (INF, 1.0, None),
        (147.69, 3.2, 1.64),
        (-67.3328, 0.1, None),  # 25
        (29.1657, 7.1, 1.48749),
        (-38.135, 1.4, 1.80384),
        (38.135, 3.1, 1.48749),
        (127.1342, 15.6, None),
        (411.4923, 3.7, 1.74),  # 30
        (-40.2846, 15.65, None),
        (-24.4631, 1.4, 1.79668),
        (-102.6504, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5920435A/table-7")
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
