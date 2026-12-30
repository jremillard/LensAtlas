"""Zoom lens, 13 elements, 72.5 to 48.3 mm, f/2.97 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d17, d26
    1: (3.0, 22.882, 9.0, 14.731264),
    2: (17.269, 11.556, 16.0, 14.731343),
    3: (34.315, 2.5, 21.0, 14.731377),
}


def rows(d6, d12, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (299.533, 3.0, 1.67),  # 1
        (43.743, 10.0, None),
        (-324.13, 2.5, 1.67),
        (83.499, 0.1, None),
        (60.426, 7.0, 1.65016),  # 5
        (-359.476, d6, None),
        (78.555, 6.0, 1.618),
        (-160.001, 1.0, None),
        (59.4, 3.0, 1.84666),
        (35.032, 2.0, None),  # 10
        (38.68, 5.0, 1.63854),
        (253.937, d12, None),
        (46.059, 6.0, 1.7552),
        (-161.049, 2.0, 1.61293),
        (40.296, 8.0, None),  # 15
        (-100.223, 3.0, 1.68893),
        (51.666, d17, None),
        (-162.014, 3.0, 1.80518),
        (164.804, 12.0, 1.62041),
        (-51.16, 0.1, None),  # 20
        (133.999, 7.0, 1.62041),
        (-203.262, 0.1, None),
        (70.899, 6.0, 1.62041),
        (178.783, 5.0, None),
        (INF, 40.0, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5914820A/embodiment-3")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
