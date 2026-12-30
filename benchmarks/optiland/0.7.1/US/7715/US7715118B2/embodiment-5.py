"""Camera lens, 9 elements, 30.9 mm, f/2.88. Optiland 0.7.1.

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

POSITIONS = {  # d13, d17
    1: (1.0, 37.002837),
    2: (11.48, 37.003433),
    3: (21.97, 37.00434),
}


def rows(d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (40.394, 3.25, 1.80518),  # 1
        (91.208, 0.1, None),
        (35.023, 1.5, 1.7725),
        (12.842, 17.28, None),
        (29.44, 4.63, 1.7725),  # 5
        (-19.024, 1.4, 1.53172),
        (80.0, 5.33, None),
        (-21.776, 1.72, 1.72825),
        (38.951, 1.21, None),
        (-229.975, 2.95, 1.6968),  # 10
        (-21.674, 0.3, None),
        (49.762, 2.91, 1.7725),
        (-46.233, d13, None),
        (-146.584, 1.5, 1.8044),
        (39.339, 0.98, None),  # 15
        (72.376, 3.25, 1.58144),
        (-45.032, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7715118B2/embodiment-5")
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
