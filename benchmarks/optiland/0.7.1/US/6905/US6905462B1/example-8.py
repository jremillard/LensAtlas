"""Endoscope objective, 4 elements, 1.063 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.053  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.4483, 1.883),  # 1
    (0.7634, 0.934, None),
    (7.0411, 1.4944, 1.713),
    (-1.5841, 0.0872, None),
    (INF, 0.3645, None),  # 5
    (INF, 0.7721, 1.514),
    (INF, 0.1245, None),
    (3.0374, 1.0336, 1.6968),
    (-1.3163, 0.3238, 1.84666),
    (-6.8892, 0.9373, None),  # 10
    (INF, 0.6227, 1.51633),
    (INF, 0.934, 1.53172),
    (INF, -0.02716341, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6905462B1/example-8")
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
