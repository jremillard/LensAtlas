"""US10989906B2/example-2: microscope tube lens, 6 elements, 180 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 22.4902

ROWS = [  # radius, thickness, index
    (35.0232, 5.5, 1.497),  # 1
    (-64.8748, 4.5, None),
    (-50.5176, 2.0, 1.801),
    (INF, 41.989, None),
    (62.6438, 3.0, 1.80518),  # 5
    (-77.4269, 8.3202, None),
    (-26.963, 2.0, 1.801),
    (40.795, 38.5908, None),
    (88.3639, 2.8, 1.80518),
    (57.3177, 4.3, None),  # 10
    (121.5478, 5.0, 1.497),
    (-35.0232, 22.95706, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US10989906B2/example-2")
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
