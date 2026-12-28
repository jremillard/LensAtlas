"""US7486445B2/embodiment-1: microscope objective, 14 elements, 3 mm, NA 1.4. Optiland 0.7.1.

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
    (7.7632, 3.0954, 1.8),  # 1
    (19.267, 2.3235, None),
    (-306.4907, 0.8, 1.618),
    (3.9504, 2.3996, None),
    (-4.4583, 2.7618, 1.63797),  # 5
    (23.8545, 4.635, 1.60298),
    (-7.4348, 0.2, None),
    (-34.3563, 1.0, 1.63797),
    (15.5126, 3.6001, 1.43873),
    (-15.4221, 0.2, None),  # 10
    (21.673, 5.1029, 1.43873),
    (-9.8562, 1.0, 1.63797),
    (-120.688, 0.1998, None),
    (12.8352, 5.3364, 1.43873),
    (-15.0118, 1.0, 1.61336),  # 15
    (8.9524, 6.4359, 1.49692),
    (-17.1268, 0.1983, None),
    (7.3998, 4.4792, 1.56879),
    (30.9403, 0.12, None),
    (3.1856, 3.6211, 1.88298),  # 20
    (1.2824, 0.53, 1.5163),
    (INF, 0.16, 1.51483),
    (INF, 0.17, 1.52426),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7486445B2/embodiment-1")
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
