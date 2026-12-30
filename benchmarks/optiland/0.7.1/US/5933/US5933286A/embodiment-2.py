"""Wide angle lens, 5 elements, 1.67 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 8  # not given in the patent
EPD = 0.084  # no value depends on it

ROWS = [  # radius, thickness, index
    (22.518, 0.8, 1.90424),  # 1
    (4.713, 2.1, None),
    (21.181, 0.8, 1.50558),
    (3.636, 7.1, None),
    (9.091, 3.4, 1.51825),  # 5
    (-12.618, 2.2, None),
    (7.929, 2.3, 1.80645),
    (-5.329, 0.1, None),
    (-4.358, 0.8, 1.85504),
    (-8.314, 0.0, None),  # 10
    (INF, 4.5, 1.51825),
    (INF, 1.890852, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5933286A/embodiment-2")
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
out["bf_air"] = None  # this program cannot calculate it
print(json.dumps(out))
