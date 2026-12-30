"""Wide-angle lens, 8 elements, 4.54 mm. Optiland 0.7.1.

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
    (1.957, 0.676, 1.497),  # 1
    (5.738, 0.125, None),
    (7.453, 0.22, 1.68),
    (4.658, 0.119, None),
    (6.529, 0.305, 1.535),  # 5
    (37.725, 0.346, None),
    (-57.373, 0.226, 1.65),
    (124.486, 0.309, None),
    (5.858, 0.272, 1.567),
    (4.151, 0.264, None),  # 10
    (6.121, 0.393, 1.544),
    (-4.457, 0.15, None),
    (-6.12, 0.22, 1.635),
    (-6.225, 0.845, None),
    (26.246, 0.28, 1.535),  # 15
    (1.652, 0.25, None),
    (INF, 0.11, 1.517),
    (INF, 0.39, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12736776B2/example-7")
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
