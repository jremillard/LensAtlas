"""US9939622B2/table-1: microscope system, 24 elements, 7.28 mm, NA 1.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 19.656

ROWS = [  # radius, thickness, index
    (-19.949, 1.0, 1.80106),  # 1
    (31.0485, 16.2552, 1.63779),
    (-21.2159, 55.208, None),
    (-26.2943, 11.4346, 1.5691),
    (-111.1346, 16.954, 1.60566),  # 5
    (-33.0053, 0.1, None),
    (37.0228, 6.114, 1.88306),
    (141.6531, 0.21, None),
    (26.0988, 4.5093, 1.63779),
    (61.8322, 2.724, 1.5691),  # 10
    (16.5391, 6.963, None),
    (-44.6574, 1.026, 1.88306),
    (38.4122, 9.337, None),
    (-13.075, 2.782, 1.63779),
    (-65.3505, 12.12, 1.49702),  # 15
    (-20.2826, 0.1, None),
    (-158.1978, 9.72, 1.43876),
    (-29.1973, 2.0, 1.63779),
    (-63.4796, 0.1, None),
    (251.4964, 17.085, 1.43876),  # 20
    (-32.4026, 2.0, 1.75504),
    (-54.4885, 0.1, None),
    (120.1836, 17.967, 1.43876),
    (-47.4192, 2.0, 1.63779),
    (-98.5222, 0.1, None),  # 25
    (51.8791, 16.552, 1.43876),
    (-159.0457, 2.1, 1.63779),
    (39.4561, 14.718, 1.43876),
    (-8064.5161, 0.1, None),
    (1368.5507, 4.569, 1.84676),  # 30
    (-202.3513, 0.1, None),
    (INF, 2.0, 1.52289),
    (INF, 0.1, None),
    (39.8121, 5.587, 1.5691),
    (52.4882, 0.1, None),  # 35
    (25.7359, 22.751, 1.5691),
    (41.0219, 0.163, None),
    (11.6703, 11.303, 1.88306),
    (6.1742, 0.732, 1.51635),
    (INF, 0.5, 1.51486),  # 40
    (INF, 0.17, 1.52347),
    (INF, -0.68655, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9939622B2/table-1")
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
out["fg1"] = value(build(ROWS[25:39]).paraxial.f2())
out["fg2"] = value(build(ROWS[3:25]).paraxial.f2())
out["fg3"] = value(build(ROWS[0:3]).paraxial.f2())
print(json.dumps(out))
