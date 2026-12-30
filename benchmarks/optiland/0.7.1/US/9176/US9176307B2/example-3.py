"""Zoom lens, 19 elements, 81.6 to 392 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 24
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d20, d24, d32
    1: (5.0373, 81.4597, 15.7565, 20.3376, 64.993995),
    2: (26.0405, 37.7472, 34.4194, 6.4059, 82.864761),
    3: (34.5903, 2.0, 30.5155, 2.0, 117.959909),
}


def rows(d8, d15, d20, d24, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (88.8502, 3.3, 1.79952),  # 1
        (65.7614, 10.3, 1.49782),
        (461.9657, 0.1, None),
        (219.2034, 5.0, 1.49782),
        (-682.7306, 0.1, None),  # 5
        (100.7146, 3.0, 1.84666),
        (72.6863, 6.3, 1.59319),
        (223.1238, d8, None),
        (454.6325, 2.0, 1.7725),
        (62.1215, 4.4, None),  # 10
        (-116.1137, 2.0, 1.755),
        (54.3078, 5.3, 1.80809),
        (-199.2381, 1.9, None),
        (-68.8551, 2.0, 1.816),
        (4047.5114, d15, None),  # 15
        (265.93, 4.7, 1.72),
        (-98.1908, 0.2, None),
        (496.8226, 7.0, 1.603),
        (-68.7179, 2.0, 1.84666),
        (-256.9321, d20, None),  # 20
        (-97.1763, 2.0, 1.834),
        (-66.4692, 1.8, 1.7725),
        (-236.7733, 3.0, None),
        (INF, d24, None),
        (33.0102, 4.0, 1.804),  # 25
        (66.4615, 15.4, None),
        (89.2303, 1.3, 1.68893),
        (18.9449, 14.0, 1.48749),
        (-52.5904, 5.2, None),
        (-30.836, 1.5, 1.816),  # 30
        (36.0629, 4.7, 1.80518),
        (-97.4474, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9176307B2/example-3")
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
