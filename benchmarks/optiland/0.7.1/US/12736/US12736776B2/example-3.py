"""Wide-angle lens, 8 elements, 4.56 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.016, 0.619, 1.497),  # 1
    (6.033, 0.104, None),
    (8.076, 0.22, 1.68),
    (4.911, 0.1, None),
    (5.718, 0.32, 1.535),  # 5
    (25.735, 0.363, None),
    (-456.166, 0.22, 1.68),
    (-451.281, 0.218, None),
    (-5.926, 0.223, 1.535),
    (-6.658, 0.172, None),  # 10
    (3.794, 0.313, 1.614),
    (2.684, 0.186, None),
    (6.475, 0.393, 1.544),
    (-3.098, 0.762, None),
    (21.089, 0.3, 1.535),  # 15
    (1.553, 0.2, None),
    (INF, 0.11, 1.517),
    (INF, 0.678, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12736776B2/example-3")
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
