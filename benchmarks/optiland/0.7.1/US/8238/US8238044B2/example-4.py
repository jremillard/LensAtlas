"""Camera lens, 15 elements, 219.988 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d16, d17, d22, d28
    1: (8.93482, 48.67817, 38.99927, 9.8706, 58.6015),
    2: (32.30173, 25.31126, 18.58195, 30.28791, 58.51021),
    3: (53.30294, 4.31005, 3.58851, 45.28135, 57.65735),
}


def rows(d11, d16, d17, d22, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (258.3171, 15.0, 1.729157),  # 1
        (-463.5027, 0.3, None),
        (118.397, 16.0, 1.59319),
        (911.5383, 3.8, None),
        (-639.7392, 3.8506, 1.85026),  # 5
        (223.5223, 9.1199, None),
        (125.4664, 12.8, 1.456),
        (-684.1438, 0.1594, None),
        (92.1119, 3.8506, 1.788001),
        (49.913, 14.5, 1.49782),  # 10
        (210.979, d11, None),
        (-4316.8254, 3.0805, 1.696797),
        (81.5657, 5.6, None),
        (-477.8628, 2.9704, 1.696797),
        (45.3786, 7.5, 1.84666),  # 15
        (85.1484, d16, None),
        (INF, d17, None),
        (146.105, 6.5, 1.49782),
        (-134.0472, 0.3, None),
        (96.7435, 12.0, 1.603001),  # 20
        (-60.575, 1.9803, 1.7495),
        (-183.0858, d22, None),
        (-118.1879, 2.2003, 1.69895),
        (50.6161, 10.7983, None),
        (84.1488, 11.5, 1.7495),  # 25
        (-60.1396, 0.11, None),
        (-71.7556, 2.2003, 1.48749),
        (444.5196, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8238044B2/example-4")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
