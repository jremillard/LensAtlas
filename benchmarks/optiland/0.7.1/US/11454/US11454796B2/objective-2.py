"""US11454796B2/objective-2: microscope objective, 17 elements, 1.8 mm, NA 1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 5.184

ROWS = [  # radius, thickness, index
    (5.9548, 4.4781, 1.7434),  # 1
    (43.9483, 1.0, 1.52033),
    (4.7878, 1.1, None),
    (-15.3287, 1.0, 1.75844),
    (3.5983, 1.6837, None),  # 5
    (-2.0873, 1.0, 1.64132),
    (8.042, 5.3744, 1.57098),
    (-4.948, 0.108, None),
    (19.9374, 1.0, 1.75844),
    (7.0959, 3.6384, 1.43986),  # 10
    (-12.1123, 0.1977, None),
    (11.5391, 1.1, 1.75844),
    (5.9242, 5.3168, 1.43986),
    (-9.956, 1.2, 1.75844),
    (-55.7363, 0.15, None),  # 15
    (11.4557, 4.1771, 1.43986),
    (-15.7843, 1.3, 1.64132),
    (10.7275, 4.7064, 1.43986),
    (-10.343, 0.15, None),
    (132.2308, 2.1385, 1.43986),  # 20
    (-18.9408, 0.15, None),
    (14.2853, 2.9932, 1.57098),
    (-78.8278, 0.15, None),
    (2.656, 3.0065, 1.80811),
    (2.6086, 0.55, 1.51825),  # 25
    (INF, 0.15, 1.51793),
    (INF, 0.17, 1.52626),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11454796B2/objective-2")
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
