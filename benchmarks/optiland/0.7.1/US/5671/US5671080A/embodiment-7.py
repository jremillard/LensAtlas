"""Camera lens, 6 elements, 24 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 5.3, None),  # 1
    (12.2339, 2.5, 1.804),
    (-12.2339, 0.01, None),
    (-12.0048, 0.8, 1.53256),
    (12.0048, 3.6474, None),  # 5
    (-5.938, 0.8, 1.801),
    (29.7515, 0.4688, None),
    (20.3173, 4.5, 1.60311),
    (-7.7736, 0.15, None),
    (83.4852, 2.9, 1.67003),  # 10
    (-11.0129, 0.46, None),
    (-8.5224, 0.9, 1.883),
    (-16.2604, 2.0, None),
    (INF, 4.63, 1.54771),
    (INF, 2.1, 1.5242),  # 15
    (INF, 8.0, 1.51633),
    (INF, 5.0, None),
    (INF, 0.75, 1.48749),
    (INF, 1.400135, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5671080A/embodiment-7")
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
