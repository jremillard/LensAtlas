"""US11402619B2/objective-4: microscope objective, 15 elements, 2.999 mm, NA 1.405. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 8.42719

ROWS = [  # radius, thickness, index
    (7.781, 3.9792, 1.74341),  # 1
    (140.6625, 2.0803, None),
    (-17.0513, 0.5, 1.77621),
    (4.4778, 2.811, None),
    (-3.3168, 3.0171, 1.83945),  # 5
    (-24.0937, 3.4278, 1.57098),
    (-6.2659, 0.15, None),
    (-323.1524, 2.3897, 1.57098),
    (-12.0653, 0.15, None),
    (87.9248, 0.5, 1.61664),  # 10
    (7.6204, 6.8839, 1.43986),
    (-9.3245, 0.5, 1.64132),
    (-38.6809, 0.15, None),
    (12.1859, 5.481, 1.43986),
    (-16.2973, 0.5, 1.64132),  # 15
    (11.3345, 4.8603, 1.43986),
    (-42.8022, 0.15, None),
    (25.4964, 3.78, 1.49846),
    (-20.1909, 0.15, None),
    (14.3302, 1.8577, 1.57098),  # 20
    (56.441, 0.15, None),
    (4.0613, 5.262, 1.83945),
    (1.3511, 0.54, 1.51825),
    (INF, 0.18, 1.51793),
    (INF, 0.17, 1.52626),  # 25
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11402619B2/objective-4")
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
