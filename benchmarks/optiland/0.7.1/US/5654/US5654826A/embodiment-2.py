"""Zoom lens, 19 elements, 81.42 to 196 mm, f/2.88 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d20, d34
    1: (1.92399, 27.22503, 18.32023, 55.999687),
    2: (38.14386, 2.30801, 7.01739, 55.999789),
}


def rows(d5, d15, d20, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (105.5399, 2.8, 1.804581),  # 1
        (73.4058, 11.4, 1.49782),
        (-570.0625, 0.1, None),
        (118.0775, 5.7, 1.49782),
        (1042.072, d5, None),  # 5
        (322.9129, 2.1, 1.748099),
        (122.5766, 3.85, None),
        (-118.7333, 3.5, 1.804581),
        (-61.433, 1.6, 1.56384),
        (262.6262, 19.63071, None),  # 10
        (-119.9235, 1.5, 1.58913),
        (42.1223, 4.5, 1.804581),
        (118.041, 2.4, None),
        (-181.3955, 1.8, 1.796681),
        (139.166, d15, None),  # 15
        (302.278, 3.3, 1.58267),
        (-143.1747, 0.1, None),
        (143.717, 6.9, 1.518601),
        (-49.941, 1.6, 1.804581),
        (-113.3388, d20, None),  # 20
        (35.6047, 4.5856, 1.49782),
        (40.1635, 4.0, None),
        (49.5891, 6.8043, 1.603001),
        (-183.9129, 7.0, None),
        (-91.5083, 2.0, 1.6727),  # 25
        (216.2384, 11.0, None),
        (40.7254, 2.2, 1.595071),
        (30.6237, 2.3696, None),
        (71.2512, 3.0, 1.716999),
        (455.0823, 5.0, None),  # 30
        (-61.3146, 3.2887, 1.804581),
        (-44.3935, 3.1258, None),
        (-29.0066, 3.3761, 1.772789),
        (-44.4133, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5654826A/embodiment-2")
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
