"""US9746658B2/objective-17: microscope objective, 27 elements, 4.5 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 12.6

ROWS = [  # radius, thickness, index
    (119.1973, 1.975, 1.88306),  # 1
    (-84.2007, 0.1, None),
    (66.6667, 1.594, 1.88306),
    (INF, 0.1, None),
    (12.8173, 2.006, 1.73806),  # 5
    (16.2941, 0.8, 1.43876),
    (10.885, 2.263, None),
    (44.8729, 0.8, 1.75504),
    (14.2645, 2.657, None),
    (-20.0, 0.8, 1.60303),  # 10
    (36.3192, 14.625, None),
    (94.8995, 1.098, 1.73806),
    (310.2945, 0.8, 1.49702),
    (21.6113, 4.211, None),
    (-10.2792, 2.153, 1.73806),  # 15
    (-1332.6436, 4.184, 1.60303),
    (-19.2575, 2.752, None),
    (-110.2738, 12.324, 1.43876),
    (-20.7355, 2.654, 1.75504),
    (-23.7108, 0.324, None),  # 20
    (185.2953, 10.684, 1.43876),
    (-22.902, 0.81, 1.75504),
    (-74.3029, 0.1, None),
    (65.8296, 14.393, 1.43876),
    (-26.328, 0.918, 1.75504),  # 25
    (-108.1782, 3.796, 1.84676),
    (-57.6791, 2.077, None),
    (61.796, 16.963, 1.43876),
    (-34.7896, 0.801, 1.63779),
    (-115.7137, 5.342, 1.43876),  # 30
    (-47.7991, 0.1, None),
    (70.9607, 6.879, 1.5691),
    (-143.4114, 0.8, 1.63779),
    (199.1341, 0.1, None),
    (30.2445, 9.957, 1.5691),  # 35
    (-156.9755, 0.811, 1.63779),
    (47.9736, 0.1, None),
    (13.3647, 11.223, 1.5691),
    (18.2608, 0.101, None),
    (7.0457, 6.13, 1.88306),  # 40
    (3.2573, 0.541, 1.51635),
    (INF, 0.25, 1.51486),
    (INF, 0.17, 1.52347),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9746658B2/objective-17")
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
