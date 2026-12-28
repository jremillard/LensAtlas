"""US4176912A/embodiment-1: microscope objective, 5 elements, 1 mm, NA 0.25. Optiland 0.7.1.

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
    (0.7572, 0.1394, 1.6583),  # 1
    (-4.1962, 0.0057, None),
    (0.5095, 0.1268, 1.618),
    (2.3636, 0.0075, None),
    (INF, 0.3419, 1.80518),  # 5
    (0.2018, 0.0522, None),
    (-0.3526, 0.3327, 1.62041),
    (-0.4692, 0.0201, None),
    (0.444, 0.0746, 1.6935),
    (-3.3023, 0.4306, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4176912A/embodiment-1")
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
