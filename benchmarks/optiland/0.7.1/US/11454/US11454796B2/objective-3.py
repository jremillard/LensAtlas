"""US11454796B2/objective-3: microscope objective, 17 elements, 1.8 mm, NA 1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 5.22

ROWS = [  # radius, thickness, index
    (5.7341, 4.9799, 1.74341),  # 1
    (10.9833, 1.0, 1.52033),
    (7.4246, 0.7302, None),
    (-13.6497, 1.0, 1.75844),
    (2.4944, 2.7941, None),  # 5
    (-2.601, 1.0, 1.64132),
    (13.2165, 3.5175, 1.57098),
    (-4.1767, 0.1, None),
    (-47.3582, 1.0, 1.75844),
    (8.8154, 3.6897, 1.43985),  # 10
    (-10.137, 0.2359, None),
    (14.5961, 1.0, 1.75844),
    (6.9303, 5.0115, 1.43985),
    (-11.5724, 1.2, 1.75844),
    (-17.712, 0.15, None),  # 15
    (9.6138, 5.5119, 1.43985),
    (-16.5762, 1.2, 1.64132),
    (7.7365, 6.6982, 1.43985),
    (-12.8125, 0.15, None),
    (310.6126, 1.8217, 1.49846),  # 20
    (-35.1301, 0.15, None),
    (12.8238, 2.4204, 1.57098),
    (-41.8387, 0.15, None),
    (2.8037, 3.4427, 1.80811),
    (2.4477, 0.3499, 1.52033),  # 25
    (INF, 0.15, 1.51793),
    (INF, 0.17, 1.52626),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11454796B2/objective-3")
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
out["fg1"] = value(build(ROWS[23:25]).paraxial.f2())
out["fg2"] = value(build(ROWS[8:23]).paraxial.f2())
out["fg3"] = value(build(ROWS[5:8]).paraxial.f2())
out["fg4"] = value(build(ROWS[0:5]).paraxial.f2())
print(json.dumps(out))
