"""Fisheye projection lens with an image inside, 23 elements, 9 mm, f/2.5001 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 35
EPD = 0.45  # no value depends on it

POSITIONS = {  # d14, d18, d49
    1: (1.9971, 6.4388, 9.35277),
    2: (2.0, 6.436, 9.37268),
    3: (1.9959, 6.44, 9.34417),
}


def rows(d14, d18, d49):
    """Surfaces 1 to 49: radius, thickness, index."""
    return [
        (57.4869, 3.5, 1.90366),  # 1
        (32.8412, 8.2423, None),
        (60.6382, 2.5, 1.83481),
        (20.5188, 10.6419, None),
        (-361.5415, 2.0, 1.51823),  # 5
        (20.2313, 3.1096, None),
        (23.9826, 10.839, 1.48749),
        (-67.2699, 7.6708, None),
        (-64.8182, 15.0, 1.72916),
        (-14.7717, 0.2, None),  # 10
        (-15.2363, 2.0, 1.80809),
        (151.8984, 2.3136, None),
        (305.7349, 7.3338, 1.59349),
        (-26.7515, d14, None),
        (80.1029, 13.6766, 1.48749),  # 15
        (-50.4608, 14.3049, None),
        (-35.9342, 3.0, 1.64769),
        (152.4302, d18, None),
        (-195.0379, 10.4123, 1.80809),
        (-44.4146, 0.2, None),  # 20
        (182.2707, 8.3401, 1.80518),
        (-137.0959, 0.2, None),
        (51.8742, 9.5509, 1.80809),
        (113.6702, 31.1807, None),
        (-150.1663, 6.2218, 1.48749),  # 25
        (-40.9249, 0.7259, None),
        (-43.4197, 2.0, 1.72825),
        (44.6563, 72.0733, None),
        (-1070.172, 8.8062, 1.72916),
        (-79.8736, 87.6792, None),  # 30
        (165.9518, 2.0, 1.59349),
        (80.3341, 13.6991, None),
        (124.9285, 4.7325, 1.84666),
        (-704.2702, 45.6947, None),
        (INF, 65.0288, None),  # 35
        (128.1733, 2.0, 1.8061),
        (63.7675, 5.0563, None),
        (96.2671, 8.4905, 1.55032),
        (-64.1496, 0.2185, None),
        (-80.0573, 2.0, 1.80518),  # 40
        (90.7356, 0.6659, None),
        (97.7586, 9.7567, 1.55032),
        (-55.6092, 2.0176, None),
        (-54.9295, 2.5, 1.80518),
        (-101.9236, 2.8224, None),  # 45
        (83.9699, 6.8375, 1.72916),
        (-468.9113, 10.0, None),
        (INF, 95.0, 1.5168),
        (INF, d49, None),  # 49
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10816780B2/example-3")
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
