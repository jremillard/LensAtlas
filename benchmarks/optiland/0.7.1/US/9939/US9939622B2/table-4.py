"""US9939622B2/table-4: microscope system, 21 elements, 6.57 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 11.826

ROWS = [  # radius, thickness, index
    (-58.4345, 3.0, 1.49702),  # 1
    (282.6302, 5.0, 1.88306),
    (-20.0714, 0.1, None),
    (498.9898, 0.8, 1.88306),
    (17.1469, 3.747, None),  # 5
    (-9.1156, 6.0, 1.84676),
    (213.4739, 4.253, 1.49702),
    (-16.5829, 1.264, None),
    (99.5836, 4.799, 1.63779),
    (-24.2617, 1.1, 1.49702),  # 10
    (34.3442, 2.908, None),
    (75.3103, 4.392, 1.84676),
    (-44.9208, 0.1, None),
    (INF, 30.0, 1.52292),
    (INF, 0.1, None),  # 15
    (17.4216, 6.0, 1.73806),
    (16.129, 7.413, None),
    (-73.3543, 1.1, 1.74956),
    (22.7869, 1.317, None),
    (32.5169, 11.56, 1.43876),  # 20
    (-200.0, 0.1, None),
    (84.7381, 6.243, 1.43876),
    (-32.2216, 1.1, 1.63779),
    (-60.0663, 0.21, None),
    (39.4928, 14.221, 1.43876),  # 25
    (-20.8827, 1.0, 1.63779),
    (-49.7276, 0.22, None),
    (24.1358, 11.893, 1.43876),
    (-73.8361, 1.0, 1.63779),
    (18.9811, 9.609, 1.43876),  # 30
    (-206.4974, 0.11, None),
    (30.5189, 3.703, 1.49702),
    (126.7745, 0.11, None),
    (26.0, 3.419, 1.88306),
    (33.9927, 0.1, None),  # 35
    (11.7647, 10.915, 1.88306),
    (13.0731, 2.027, None),
    (INF, 0.15, 1.52103),
    (INF, -0.61945, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9939622B2/table-4")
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
