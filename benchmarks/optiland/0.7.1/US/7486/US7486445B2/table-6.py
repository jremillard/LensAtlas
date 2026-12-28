"""US7486445B2/table-6: microscope objective, 15 elements, 3 mm, NA 1.4. Optiland 0.7.1.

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
    (8.1656, 5.5869, 1.8),  # 1
    (16.5008, 2.1379, 1.5163),
    (3.3602, 2.38, None),
    (-3.4357, 1.0, 1.61336),
    (6.3221, 6.0366, 1.49692),  # 5
    (-5.7331, 0.5564, None),
    (111.2141, 1.0, 1.63797),
    (11.7519, 4.512, 1.43873),
    (-7.0014, 0.65, None),
    (-6.4397, 1.0, 1.63797),  # 10
    (33.2401, 2.7514, 1.43873),
    (-13.5205, 0.2, None),
    (12.7994, 3.7597, 1.43873),
    (-30.7512, 1.0, 1.63797),
    (9.5805, 6.3021, 1.49692),  # 15
    (-15.6845, 0.1819, None),
    (17.9821, 1.9585, 1.56879),
    (INF, 0.0996, None),
    (5.4383, 4.7312, 1.58909),
    (4.8347, 0.15, None),  # 20
    (2.4236, 2.4899, 1.88298),
    (1.1911, 0.45, 1.5163),
    (INF, 0.16, 1.51483),
    (INF, 0.17, 1.52426),
    (INF, 0.0, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7486445B2/table-6")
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
