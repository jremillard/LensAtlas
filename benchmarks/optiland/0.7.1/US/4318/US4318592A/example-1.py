"""Zoom lens, 16 elements, 15.208 to 149.27 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 0.76  # no value depends on it

POSITIONS = {  # d6, d11, d14, d27
    1: (0.8281, 63.25296, 4.0, 65.60315),
    2: (60.5778, 3.488, 4.0152, 65.60322),
}


def rows(d6, d11, d14, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (172.36, 4.0, 1.80518),  # 1
        (77.73, 1.2, None),
        (78.879, 17.0, 1.60311),
        (-350.23, 0.2, None),
        (74.783, 10.25, 1.60311),  # 5
        (280.66, d6, None),
        (138.98, 1.5, 1.713),
        (25.29, 8.42, None),
        (-35.701, 1.5, 1.713),
        (27.166, 5.0, 1.80518),  # 10
        (235.35, d11, None),
        (-38.579, 1.25, 1.7725),
        (50.59, 4.0, 1.80518),
        (-1267.41, d14, None),
        (-273.23, 6.28, 1.51118),  # 15
        (-33.315, 0.3, None),
        (117.91, 8.86, 1.48749),
        (-29.991, 1.4, 1.8061),
        (-97.225, 47.32, None),
        (114.74, 7.7, 1.48749),  # 20
        (-104.96, 2.0, None),
        (80.589, 1.8, 1.7859),
        (41.325, 10.35, 1.51633),
        (-230.46, 1.79, None),
        (73.398, 1.6, 1.7552),  # 25
        (33.878, 8.84, 1.51118),
        (4453.8, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4318592A/example-1")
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
print(json.dumps(out))
