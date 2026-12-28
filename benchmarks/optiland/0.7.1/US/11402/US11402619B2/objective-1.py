"""US11402619B2/objective-1: microscope objective, 15 elements, 2.987 mm, NA 1.403. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 8.38152

ROWS = [  # radius, thickness, index
    (7.4941, 3.9456, 1.7434),  # 1
    (317.4945, 1.9038, None),
    (-14.2972, 0.6596, 1.77621),
    (4.2529, 2.4336, None),
    (-3.2797, 3.2378, 1.83945),  # 5
    (-31.7183, 3.342, 1.57098),
    (-6.2229, 0.15, None),
    (101.2901, 2.4741, 1.57098),
    (-12.6033, 0.15, None),
    (81.3837, 0.5, 1.64132),  # 10
    (8.1587, 6.6916, 1.43986),
    (-9.1821, 0.5, 1.64132),
    (-40.0585, 0.15, None),
    (11.6353, 5.8504, 1.43986),
    (-24.2989, 0.5, 1.64132),  # 15
    (9.6779, 5.1443, 1.43986),
    (-76.4362, 0.15, None),
    (41.8367, 3.945, 1.57098),
    (-19.1349, 0.15, None),
    (10.6109, 1.9283, 1.57098),  # 20
    (28.648, 0.15, None),
    (3.6916, 4.7638, 1.80811),
    (1.3126, 0.55, 1.51825),
    (INF, 0.18, 1.51793),
    (INF, 0.17, 1.52626),  # 25
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11402619B2/objective-1")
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
