"""US9746658B2/objective-16: microscope objective, 25 elements, 4.5 mm, NA 1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 11.7

ROWS = [  # radius, thickness, index
    (53.5056, 2.741, 1.88306),  # 1
    (-64.1504, 0.1, None),
    (12.0682, 2.076, 1.73806),
    (15.448, 0.8, 1.43876),
    (10.7606, 2.177, None),  # 5
    (41.8941, 0.8, 1.75504),
    (12.7149, 3.245, None),
    (-14.1045, 0.8, 1.60303),
    (-123.54, 15.497, None),
    (43.4343, 0.8, 1.49702),  # 10
    (14.2396, 4.969, None),
    (-11.7279, 2.12, 1.73806),
    (33.1761, 4.491, 1.60303),
    (-22.1833, 2.268, None),
    (-170.5645, 11.959, 1.43876),  # 15
    (-20.4571, 2.386, 1.75504),
    (-24.1614, 0.1, None),
    (111.0317, 8.731, 1.43876),
    (-25.9302, 0.1, None),
    (-27.274, 0.8, 1.75504),  # 20
    (-109.2684, 0.1, None),
    (90.2641, 12.129, 1.43876),
    (-23.9768, 1.331, 1.75504),
    (-93.4075, 4.073, 1.84676),
    (-50.0401, 2.993, None),  # 25
    (61.1831, 14.17, 1.43876),
    (-33.3718, 0.837, 1.63779),
    (-112.1092, 4.715, 1.43876),
    (-45.7927, 0.1, None),
    (72.7399, 6.993, 1.5691),  # 30
    (-149.0681, 0.8, 1.63779),
    (215.652, 0.122, None),
    (30.4567, 10.007, 1.5691),
    (-164.1406, 0.891, 1.63779),
    (45.2412, 0.222, None),  # 35
    (13.0577, 11.171, 1.5691),
    (16.1435, 0.144, None),
    (6.8342, 6.054, 1.88306),
    (3.2441, 0.652, 1.51635),
    (INF, 0.362, 1.51486),  # 40
    (INF, 0.17, 1.52347),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9746658B2/objective-16")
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
