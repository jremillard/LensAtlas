"""Zoom lens, 12 elements, 0.589 to 1.624 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.029  # no value depends on it

POSITIONS = {  # d6, d11, d13, d24
    1: (0.056, 1.141, 0.644, 0.6964242),
    2: (0.66, 0.828, 0.353, 0.6965511),
    3: (1.018, 0.269, 0.554, 0.696909),
}


def rows(d6, d11, d13, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (7.033, 0.114, 1.805),  # 1
        (2.143, 0.158, None),
        (2.796, 0.315, 1.603),
        (-15.015, 0.006, None),
        (1.869, 0.36, 1.651),  # 5
        (-77.656, d6, None),
        (INF, 0.063, 1.713),
        (0.905, 0.177, None),
        (-2.511, 0.063, 1.643),
        (0.972, 0.164, 1.847),  # 10
        (3.401, d11, None),
        (2.347, 0.139, 1.62),
        (INF, d13, None),
        (INF, 0.158, None),
        (1.135, 0.151, 1.62),  # 15
        (-4.127, 0.006, None),
        (0.929, 0.148, 1.62),
        (1.421, 0.208, None),
        (-1.024, 0.237, 1.847),
        (0.948, 0.17, None),  # 20
        (17.254, 0.17, 1.713),
        (-0.726, 0.006, None),
        (0.831, 0.117, 1.67),
        (2.965, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4261648A/table-v")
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
out["f_II"] = None  # this program cannot calculate it
print(json.dumps(out))
