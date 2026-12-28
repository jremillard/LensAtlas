"""US11016281B2/table-5: microscope system, 19 elements, NA 1.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 7.375
OBJECT_DISTANCE = 156.927

ROWS = [  # radius, thickness, index
    (-40.6619, 3.03, 1.64825),  # 1
    (50.71, 6.024, 1.83932),
    (-84.3099, 0.697, None),
    (102.8477, 3.474, 1.81077),
    (37.5679, 7.732, 1.48915),  # 5
    (-68.7541, 119.0, None),
    (7.7872, 4.056, 1.74341),
    (160.5239, 2.0396, None),
    (-15.9215, 0.5, 1.77621),
    (4.4975, 2.7792, None),  # 10
    (-3.3871, 3.016, 1.83945),
    (-21.2446, 3.339, 1.57098),
    (-6.2225, 0.15, None),
    (-96.6908, 2.165, 1.57098),
    (-11.8705, 0.15, None),  # 15
    (71.7589, 0.5, 1.61664),
    (7.4439, 7.02, 1.43986),
    (-8.9209, 0.5, 1.64132),
    (-38.1374, 0.15, None),
    (12.8588, 5.162, 1.43986),  # 20
    (-16.5897, 0.5, 1.64132),
    (11.9163, 5.046, 1.43986),
    (-31.1937, 0.15, None),
    (25.3193, 3.895, 1.43986),
    (-18.406, 0.15, None),  # 25
    (14.9285, 1.963, 1.57098),
    (78.3319, 0.15, None),
    (4.1166, 5.348, 1.83945),
    (1.319, 0.54, 1.51825),
    (INF, 0.18, 1.51793),  # 30
    (INF, 0.17, 1.52626),
    (INF, 0.0001, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11016281B2/table-5")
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


lens = build(ROWS, OBJECT_DISTANCE)
out = {}
out["m"] = abs(value(lens.paraxial.magnification()))
print(json.dumps(out))
