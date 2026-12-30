"""Zoom lens, 20 elements, 28.87 to 72.65 mm, f/2.91. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16, d25, d35
    1: (2.694, 9.782, 6.786, 39.09476),
    2: (16.985, 3.828, 2.409, 52.94111),
    3: (27.814, 0.985, 0.997, 61.21042),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (1.7698, 1.51609e-05, -2.40934e-09, -3.815e-11, 3.90581e-13),
    20: (-0.3805, -1.01321e-05, 2.64212e-10, -9.59136e-12, -5.6031e-14),
    32: (-6.2476, 2.39974e-05, -2.88771e-08, -1.11697e-10, 1.02647e-12),
    35: (12.8865, 2.35429e-05, 4.67954e-08, 1.1988e-10, -1.40158e-13),
}  # fmt: skip


def rows(d6, d16, d25, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (333.1075, 1.8, 1.84666),  # 1
        (77.6323, 1.0, None),
        (74.5678, 7.5878, 1.6968),
        (-899.7118, 0.2, None),
        (47.0695, 5.5826, 1.7725),  # 5
        (92.1616, d6, None),
        (91.4948, 0.2, 1.5361),
        (60.7311, 1.0, 1.804),
        (15.3347, 5.7, None),
        (-49.6859, 0.8, 1.804),  # 10
        (56.8731, 0.1, None),
        (34.3769, 5.0582, 1.80518),
        (-70.7589, 3.8077, None),
        (-17.7484, 1.0, 1.48749),
        (88.895, 2.4, 1.80518),  # 15
        (-400.8377, d16, None),
        (INF, 0.8, None),
        (32.9501, 4.5533, 1.497),
        (218.9272, 0.334, None),
        (42.2568, 0.2, 1.5361),  # 20
        (50.5518, 4.1798, 1.48749),
        (774.1028, 0.2883, None),
        (-1096.67, 4.9331, 1.497),
        (-36.1775, 1.0, 1.84666),
        (-80.5109, d25, None),  # 25
        (57.8584, 3.3516, 1.48749),
        (851.4063, 0.11, None),
        (37.524, 8.2312, 1.497),
        (-46.1404, 4.8987, None),
        (-40.8554, 1.0, 1.834),  # 30
        (34.9959, 0.2, 1.5361),
        (39.0704, 0.2, None),
        (34.4669, 5.8463, 1.58144),
        (-77.0642, 0.2, 1.5361),
        (-56.7993, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7075731B1/embodiment")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
