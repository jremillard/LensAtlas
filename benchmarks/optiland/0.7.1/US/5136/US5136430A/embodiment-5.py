"""Zoom lens, 18 elements, 200 to 600 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 27  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d16, d21, d24, d31
    1: (0.25, 72.139, 34.246, 119.863397),
    2: (38.473, 36.625, 31.537, 119.866365),
    3: (50.858, 2.29, 53.487, 119.865838),
}


def rows(d16, d21, d24, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (321.821, 12.0, 1.49782),  # 1
        (-729.411, 0.2, None),
        (136.902, 5.8, 1.75692),
        (93.5, 19.0, 1.49782),
        (441.164, 63.989, None),  # 5
        (-2227.832, 3.9, 1.713),
        (173.14, 5.7, None),
        (-455.08, 3.9, 1.74443),
        (157.808, 1.7, None),
        (168.319, 7.6, 1.68893),  # 10
        (-626.652, 25.782, None),
        (211.907, 5.2, 1.62041),
        (-736.731, 0.2, None),
        (196.394, 3.2, 1.7552),
        (124.0, 7.2, 1.49782),  # 15
        (-600.71, d16, None),
        (7570.71, 2.0, 1.6516),
        (68.03, 5.5, None),
        (-76.369, 2.3, 1.713),
        (65.631, 4.0, 1.86074),  # 20
        (409.227, d21, None),
        (176.858, 6.9, 1.6228),
        (-48.0, 2.3, 1.75692),
        (-131.074, d24, None),
        (72.169, 5.0, 1.49782),  # 25
        (142.978, 49.0, None),
        (123.125, 5.1, 1.54739),
        (-116.0, 16.3, None),
        (-60.0, 2.0, 1.79668),
        (109.778, 6.0, 1.51835),  # 30
        (-108.343, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5136430A/embodiment-5")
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
