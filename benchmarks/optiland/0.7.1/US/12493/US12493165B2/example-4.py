"""US12493165B2/example-4: microscope objective, 6 elements, 45 mm, NA 0.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 11.7

ROWS = [  # radius, thickness, index
    (12.3154, 4.037, 1.51823),  # 1
    (-85.5752, 1.001, None),
    (9.5667, 2.564, 1.43875),
    (-29.1238, 3.224, 1.804),
    (7.376, 12.552, None),  # 5
    (-8.0645, 3.331, 1.57501),
    (17.3049, 5.159, 1.43875),
    (-11.8701, 0.3, None),
    (66.3467, 1.533, 1.883),
    (-26.3865, 16.31, None),  # 10
    (INF, -0.00738, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12493165B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["fg1"] = value(build(ROWS[8:10]).paraxial.f2())
out["fg2"] = value(build(ROWS[2:8]).paraxial.f2())
out["fg3"] = value(build(ROWS[0:2]).paraxial.f2())
print(json.dumps(out))
