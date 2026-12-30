"""Zoom lens, 12 elements, 40 to 90.001 mm, f/4.17 to 7.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d17, d23
    1: (3.453, 1.7456, 14.5896, 9.880008),
    2: (7.7565, 3.1801, 9.0052, 24.072818),
    3: (13.8317, 5.2051, 4.3151, 40.916138),
}


def rows(d6, d11, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-117.413, 1.5, 1.80384),  # 1
        (33.668, 1.0, None),
        (33.691, 5.3, 1.62041),
        (-45.434, 0.1, None),
        (28.965, 2.6, 1.62041),  # 5
        (64.438, d6, None),
        (-22.813, 1.1, 1.80411),
        (13.717, 3.1, 1.74077),
        (-92.593, 0.8, None),
        (-777.56, 2.0, 1.5168),  # 10
        (-19.125, d11, None),
        (INF, 2.0, None),
        (-14.37, 5.7, 1.5186),
        (-9.069, 1.4, 1.86074),
        (-13.774, 0.1, None),  # 15
        (70.726, 2.7, 1.5186),
        (-26.349, d17, None),
        (-42.936, 3.4, 1.7552),
        (-18.726, 2.2, None),
        (-17.565, 1.3, 1.84042),  # 20
        (-81.915, 4.0, None),
        (-18.575, 1.4, 1.713),
        (-67.331, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5530593A/embodiment-3")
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
