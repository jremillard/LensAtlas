"""Zoom lens, 18 elements, 81.6 to 392 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d18, d22, d30
    1: (4.9581, 80.4033, 15.8892, 21.3886, 66.550689),
    2: (26.3218, 37.3598, 34.3003, 7.0919, 84.165759),
    3: (34.9568, 2.0, 30.3362, 2.0, 120.054723),
}


def rows(d6, d13, d18, d22, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (88.3109, 3.3, 1.79952),  # 1
        (64.9396, 13.3, 1.49782),
        (-396.6101, 0.1, None),
        (91.4065, 3.0, 1.84666),
        (67.3855, 6.9, 1.59319),  # 5
        (226.2386, d6, None),
        (289.4312, 2.0, 1.7725),
        (59.5668, 4.4, None),
        (-109.2759, 2.0, 1.755),
        (53.9405, 5.4, 1.80809),  # 10
        (-193.3459, 1.9, None),
        (-68.172, 2.0, 1.816),
        (3004.7073, d13, None),
        (272.5667, 4.7, 1.72),
        (-97.9868, 0.2, None),  # 15
        (349.435, 7.0, 1.603),
        (-70.7966, 2.0, 1.84666),
        (-296.8721, d18, None),
        (-100.973, 2.0, 1.834),
        (-66.4844, 1.8, 1.7725),  # 20
        (-319.2856, 3.0, None),
        (INF, d22, None),
        (33.4163, 4.0, 1.804),
        (69.6041, 15.3, None),
        (87.7229, 1.3, 1.68893),  # 25
        (19.0435, 14.0, 1.48749),
        (-54.4058, 5.3, None),
        (-31.0254, 1.5, 1.816),
        (37.8341, 4.5, 1.80518),
        (-92.5488, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9176307B2/example-2")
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
