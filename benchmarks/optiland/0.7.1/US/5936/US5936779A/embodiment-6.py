"""Camera lens, 11 elements, 44.95 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-1375.2494, 3.926, 1.73234),  # 1
    (-64.881, 0.15, None),
    (24.1112, 4.5, 1.48915),
    (15.7678, 4.796, None),
    (-25.4624, 3.871, 1.67158),  # 5
    (33.7979, 3.712, None),
    (40.242, 3.5, 1.85504),
    (-48.6363, 1.256, None),
    (INF, 4.141, None),
    (-28.8331, 7.567, 1.48915),  # 10
    (-14.4272, 4.14, 1.63004),
    (-23.0141, 9.019, None),
    (-29.3072, 3.65, 1.80642),
    (65.4608, 8.666, 1.48915),
    (-28.5943, 11.509, None),  # 15
    (144.8802, 10.147, 1.48915),
    (-29.063, 2.0, 1.58566),
    (-49.0875, 1.5, None),
    (70.6074, 4.0, 1.48915),
    (-880.8777, 1.8, None),  # 20
    (INF, 2.0, 1.51825),
    (INF, 2.0, None),
    (INF, 18.0, 1.51825),
    (INF, 4.0, None),
    (INF, 55.0, 1.58566),  # 25
    (INF, 1.0, None),
    (INF, 10.0, 1.51825),
    (INF, 1.136832, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5936779A/embodiment-6")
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
