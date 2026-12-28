"""US10948704B2/objective-4: microscope objective, 15 elements, 2.999 mm, NA 1.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 8.45718

ROWS = [  # radius, thickness, index
    (7.7872, 4.056, 1.74341),  # 1
    (160.5239, 2.0396, None),
    (-15.9215, 0.5, 1.77621),
    (4.4975, 2.7792, None),
    (-3.3871, 3.016, 1.83945),  # 5
    (-21.2446, 3.339, 1.57098),
    (-6.2225, 0.15, None),
    (-96.6908, 2.165, 1.57098),
    (-11.8705, 0.15, None),
    (71.7589, 0.5, 1.61664),  # 10
    (7.4439, 7.02, 1.43986),
    (-8.9209, 0.5, 1.64132),
    (-38.1374, 0.15, None),
    (12.8588, 5.162, 1.43986),
    (-16.5897, 0.5, 1.64132),  # 15
    (11.9163, 5.046, 1.43986),
    (-31.1937, 0.15, None),
    (25.3193, 3.895, 1.43986),
    (-18.406, 0.15, None),
    (14.9285, 1.963, 1.57098),  # 20
    (78.3319, 0.15, None),
    (4.1166, 5.348, 1.83945),
    (1.319, 0.54, 1.51825),
    (INF, 0.18, 1.51793),
    (INF, 0.17, 1.52626),  # 25
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US10948704B2/objective-4")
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
out["fg1"] = value(build(ROWS[4:23]).paraxial.f2())
out["fg2"] = value(build(ROWS[0:4]).paraxial.f2())
print(json.dumps(out))
