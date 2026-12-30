"""Camera lens, 6 elements, 9.284 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 4
EPD = 0.46  # no value depends on it

ROWS = [  # radius, thickness, index
    (-11.154, 1.0, 1.5168),  # 1
    (8.606, 3.414, None),
    (15.6, 1.56, 1.8467),
    (-19.46, 0.078, None),
    (5.575, 2.833, 1.618),  # 5
    (-7.362, 0.0, None),
    (-7.965, 0.6, 1.8467),
    (4.678, 0.684, None),
    (-7.264, 1.073, 1.804),
    (-7.264, 0.1, None),  # 10
    (9.753, 4.94, 1.804),
    (-25.715, 2.944, None),
    (INF, 0.3, 1.5168),
    (INF, 5.045, None),
    (INF, 0.4, 1.5168),  # 15
    (INF, 0.2, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12663616B2/embodiment-5")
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
