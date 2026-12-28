"""US7486445B2/embodiment-7: microscope objective, 15 elements, 3 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.4

ROWS = [  # radius, thickness, index
    (7.1509, 5.2239, 1.738),  # 1
    (30.6009, 1.7874, 1.48745),
    (2.9053, 2.1844, None),
    (-2.9264, 1.0, 1.63797),
    (9.8163, 4.7091, 1.49692),  # 5
    (-5.0977, 0.144, None),
    (-122.4166, 1.0, 1.63797),
    (10.1548, 4.4472, 1.43873),
    (-10.3306, 0.5967, None),
    (-25.6089, 1.099, 1.63797),  # 10
    (13.2349, 3.9658, 1.43873),
    (-22.5473, 2.1217, None),
    (10.205, 4.4423, 1.49692),
    (-36.0738, 1.0, 1.63797),
    (6.9187, 6.5664, 1.49692),  # 15
    (-57.7398, 0.2, None),
    (15.6297, 1.8853, 1.56879),
    (INF, 0.1, None),
    (4.6584, 4.0482, 1.58909),
    (4.6997, 0.15, None),  # 20
    (2.015, 1.9082, 1.88298),
    (1.0707, 0.48, 1.5163),
    (INF, 0.16, 1.51483),
    (INF, 0.17, 1.52426),
    (INF, 0.0, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7486445B2/embodiment-7")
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
