"""US12535649B2/objective-2: microscope objective, 13 elements, 3.6 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.76

ROWS = [  # radius, thickness, index
    (14.385, 2.194, 1.7888),  # 1
    (-7.2372, 1.191, 1.48749),
    (4.5205, 2.585, None),
    (-2.8933, 2.57, 1.65412),
    (105.9012, 4.804, 1.56907),  # 5
    (-6.0577, 0.2, None),
    (93.6689, 5.015, 1.43875),
    (-6.285, 0.692, 1.6134),
    (10.3822, 4.284, 1.43875),
    (-20.2765, 0.25, None),  # 10
    (12.1339, 6.128, 1.43875),
    (-14.1151, 2.616, 1.65412),
    (-42.9739, 0.2, None),
    (21.2762, 1.587, 1.6134),
    (7.8854, 5.456, 1.43875),  # 15
    (-39.2527, 0.15, None),
    (10.033, 2.23, 1.56907),
    (28.3283, 0.2, None),
    (5.5903, 2.306, 1.883),
    (9.4059, 4.04, None),  # 20
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12535649B2/objective-2")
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
