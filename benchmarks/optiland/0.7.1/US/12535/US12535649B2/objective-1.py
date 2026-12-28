"""US12535649B2/objective-1: microscope objective, 13 elements, 3.6 mm, NA 0.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.544

ROWS = [  # radius, thickness, index
    (13.6986, 2.122, 1.7888),  # 1
    (-7.126, 1.21, 1.48749),
    (4.4665, 2.437, None),
    (-2.8444, 2.57, 1.65412),
    (26.5773, 5.033, 1.56907),  # 5
    (-6.0569, 0.2, None),
    (65.9501, 5.189, 1.43875),
    (-6.4582, 1.01, 1.6134),
    (10.2578, 4.207, 1.43875),
    (-22.5186, 0.25, None),  # 10
    (12.1348, 5.904, 1.43875),
    (-14.1869, 2.398, 1.65412),
    (-39.7597, 0.2, None),
    (20.8088, 1.55, 1.6134),
    (7.7306, 5.641, 1.43875),  # 15
    (-44.3339, 0.15, None),
    (10.2529, 2.125, 1.56907),
    (27.1526, 0.2, None),
    (5.4648, 2.262, 1.883),
    (9.406, 4.04, None),  # 20
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12535649B2/objective-1")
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
out["fg1"] = value(build(ROWS[10:20]).paraxial.f2())
out["fg2"] = value(build(ROWS[0:10]).paraxial.f2())
print(json.dumps(out))
