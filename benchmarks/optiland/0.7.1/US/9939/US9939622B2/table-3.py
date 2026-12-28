"""US9939622B2/table-3: microscope system, 23 elements, 5.7 mm, NA 1.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 12.54

ROWS = [  # radius, thickness, index
    (-60.2158, 1.8218, 1.80106),  # 1
    (-17.5946, 0.8, 1.63779),
    (19.0111, 6.6958, None),
    (-17.0454, 7.43, 1.5691),
    (48.7177, 9.5728, 1.71303),  # 5
    (-29.6073, 0.6, None),
    (121.8691, 3.525, 1.88306),
    (-54.2902, 11.22, None),
    (-34.3345, 0.8, 1.43876),
    (132.8169, 29.556, None),  # 10
    (95.6489, 0.8, 1.49702),
    (31.9133, 12.712, None),
    (-21.5497, 1.77, 1.63779),
    (-388.5025, 4.821, 1.49702),
    (-36.2738, 0.494, None),  # 15
    (-219.9035, 20.083, 1.43876),
    (-24.7353, 2.0, 1.63779),
    (-31.1155, 0.1, None),
    (-826.8075, 8.514, 1.43876),
    (-39.6122, 2.0, 1.75504),  # 20
    (-107.0438, 0.1, None),
    (302.3318, 11.5, 1.43876),
    (-40.0262, 2.0, 1.75504),
    (-76.9804, 0.1, None),
    (67.8512, 11.647, 1.43876),  # 25
    (-86.0405, 2.0, 1.63779),
    (59.2521, 8.781, 1.43876),
    (-332.2263, 0.1, None),
    (302.4966, 4.365, 1.67276),
    (-166.2986, 0.1, None),  # 30
    (INF, 2.0, 1.52289),
    (INF, 3.868, None),
    (90.9917, 9.7, 1.5691),
    (-805.2777, 0.842, None),
    (29.4368, 24.859, 1.5691),  # 35
    (35.5773, 0.482, None),
    (15.5683, 14.311, 1.88306),
    (14.1824, 1.076, 1.51635),
    (INF, 0.5, 1.51486),
    (INF, 0.17, 1.52347),  # 40
    (INF, -0.53797, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9939622B2/table-3")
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
out["fg1"] = value(build(ROWS[24:38]).paraxial.f2())
out["fg2"] = value(build(ROWS[10:24]).paraxial.f2())
out["fg3"] = value(build(ROWS[0:10]).paraxial.f2())
print(json.dumps(out))
