"""US4176912A/embodiment-2: microscope objective, 5 elements, 1 mm, NA 0.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.5

ROWS = [  # radius, thickness, index
    (0.7745, 0.1394, 1.6583),  # 1
    (-4.1826, 0.0057, None),
    (0.5182, 0.1308, 1.618),
    (2.2705, 0.0075, None),
    (INF, 0.342, 1.80518),  # 5
    (0.2109, 0.0597, None),
    (-0.3726, 0.3328, 1.62041),
    (-0.4729, 0.0201, None),
    (0.4454, 0.0746, 1.6935),
    (-4.155, 0.4311, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4176912A/embodiment-2")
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
print(json.dumps(out))
