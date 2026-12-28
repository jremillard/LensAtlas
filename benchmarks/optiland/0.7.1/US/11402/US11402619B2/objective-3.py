"""US11402619B2/objective-3: microscope objective, 15 elements, 2.999 mm, NA 1.415. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 8.48717

ROWS = [  # radius, thickness, index
    (7.8414, 3.8411, 1.7434),  # 1
    (145.3293, 2.01, None),
    (-18.4288, 0.9358, 1.77621),
    (4.4146, 2.8479, None),
    (-3.3607, 3.1274, 1.83945),  # 5
    (-23.4041, 3.2831, 1.57098),
    (-6.4903, 0.15, None),
    (-183.18, 2.6566, 1.57098),
    (-11.2219, 0.15, None),
    (64.1462, 0.5, 1.64132),  # 10
    (7.69, 6.9499, 1.43986),
    (-9.6567, 0.5, 1.64132),
    (-35.8722, 0.15, None),
    (12.2707, 5.8461, 1.43986),
    (-14.7222, 0.5, 1.64132),  # 15
    (11.834, 4.5709, 1.43986),
    (-40.7795, 0.15, None),
    (32.2528, 3.3455, 1.57098),
    (-19.5814, 0.15, None),
    (14.5548, 1.6998, 1.57098),  # 20
    (40.9917, 0.15, None),
    (4.0219, 5.2034, 1.83945),
    (1.288, 0.5525, 1.51825),
    (INF, 0.1801, 1.51793),
    (INF, 0.17, 1.52626),  # 25
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11402619B2/objective-3")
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
