"""US10948704B2/embodiment-1: microscope objective, 8 elements, 45 mm, NA 0.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius, thickness, index
    (14.0427, 3.57, 1.49846),  # 1
    (-185.9612, 0.301, None),
    (18.1858, 3.897, 1.43986),
    (-20.4365, 1.561, 1.48915),
    (20.1257, 0.471, None),  # 5
    (8.5226, 2.977, 1.43986),
    (-36.266, 2.523, 1.75844),
    (5.7177, 2.746, None),
    (-7.3477, 1.733, 1.51825),
    (10.1728, 3.09, 1.43986),  # 10
    (-9.8755, 8.021, None),
    (22.1977, 3.268, 1.51825),
    (-20.4097, 13.244, None),
    (INF, 0.17, 1.52626),
    (INF, 0.00891, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US10948704B2/embodiment-1")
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
out["fg1"] = value(build(ROWS[8:13]).paraxial.f2())
out["fg2"] = value(build(ROWS[0:8]).paraxial.f2())
print(json.dumps(out))
