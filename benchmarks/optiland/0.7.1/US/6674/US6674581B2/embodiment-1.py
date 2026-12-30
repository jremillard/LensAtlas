"""Zoom lens, 16 elements, 16.5 to 330 mm, f/2.4 to 5.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 15
EPD = 0.83  # no value depends on it

POSITIONS = {  # d5, d11, d14, d31
    1: (0.976, 72.15, 17.195, 0.000295),
    2: (75.701, 10.509, 4.112, -0.000624),
}


def rows(d5, d11, d14, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (164.503, 2.441, 1.81264),  # 1
        (75.787, 10.038, 1.62286),
        (-975.027, 0.117, None),
        (73.436, 6.396, 1.71615),
        (194.68, d5, None),  # 5
        (94.382, 1.367, 1.7762),
        (16.011, 7.417, None),
        (-69.864, 1.172, 1.7762),
        (69.864, 0.049, None),
        (29.084, 3.799, 1.81264),  # 10
        (108.952, d11, None),
        (-35.768, 1.172, 1.80811),
        (64.907, 2.676, 1.81264),
        (-346.174, d14, None),
        (INF, 2.607, None),  # 15
        (336.976, 5.4, 1.62286),
        (-65.101, 0.117, None),
        (143.651, 4.56, 1.62286),
        (-143.651, 0.117, None),
        (61.422, 11.093, 1.48914),  # 20
        (-37.634, 1.562, 1.81077),
        (-502.377, 1.094, None),
        (45.077, 8.779, 1.62286),
        (-87.381, 0.137, None),
        (464.633, 4.404, 1.48914),  # 25
        (-75.953, 1.367, 1.81077),
        (29.349, 12.337, None),
        (90.467, 4.424, 1.62286),
        (-90.467, 62.212, None),
        (INF, 5.0, 1.51824),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6674581B2/embodiment-1")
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
print(json.dumps(out))
