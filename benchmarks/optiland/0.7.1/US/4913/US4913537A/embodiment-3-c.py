"""Camera lens, 9 elements, 91.6 mm, f/9.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (10.6, 4.61, 1.734),  # 1
    (27.705, 0.59, None),
    (-35.292, 0.8, 1.68893),
    (11.277, 1.54, None),
    (41.741, 1.3, 1.79952),  # 5
    (-21.781, 1.09, None),
    (INF, 1.0, None),
    (274.4312, 0.9463, 1.79952),
    (31.2261, 0.4918, None),
    (23.6553, 2.839, 1.59551),  # 10
    (-12.1674, 0.566, None),
    (-11.5072, 0.9463, 1.7859),
    (-586.2819, 1.0, None),
    (-121.7253, 0.8092, 1.834),
    (16.6085, 0.2268, None),  # 15
    (13.8462, 2.3266, 1.5927),
    (-11.7545, 1.1943, None),
    (-10.2069, 0.8092, 1.83481),
    (-39.1844, 46.878567, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4913537A/embodiment-3-c")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
