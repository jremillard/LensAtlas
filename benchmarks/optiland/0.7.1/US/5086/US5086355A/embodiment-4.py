"""Camera lens, 7 elements, 68 mm, f/7. Optiland 0.7.1.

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
    (11.02, 3.93, 1.78831),  # 1
    (24.66, 1.08, None),
    (-44.1, 1.3, 1.584),
    (9.35, 1.93, None),
    (18.26, 2.15, 1.4914),  # 5
    (-18.26, 1.1, None),
    (INF, 1.7, None),
    (-500.0, 1.85, 1.584),
    (-25.0, 0.93, None),
    (-25.26, 1.0, 1.85),  # 10
    (30.54, 0.72, None),
    (19.34, 2.59, 1.5927),
    (-13.37, 1.05, None),
    (-11.77, 0.67, 1.805),
    (-369.65, 35.271858, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5086355A/embodiment-4")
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
