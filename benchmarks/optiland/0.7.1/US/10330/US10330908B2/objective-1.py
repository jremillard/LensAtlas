"""US10330908B2/objective-1: microscope objective, 14 elements, 17.973 mm, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 21.5676

ROWS = [  # radius, thickness, index
    (24.5431, 6.47, 1.88306),  # 1
    (76.7834, 7.688, 1.48751),
    (17.7931, 3.305, None),
    (-50.6036, 2.0, 1.49702),
    (14.1712, 5.663, None),  # 5
    (-12.9252, 2.3, 1.73806),
    (-33.8972, 9.626, 1.83486),
    (-22.1524, 0.625, None),
    (32.8164, 3.65, 1.63779),
    (23.0178, 9.876, 1.49702),  # 10
    (-38.097, 0.3, None),
    (-2466.6626, 3.4, 1.63779),
    (22.0851, 11.109, 1.43876),
    (-20.5768, 3.5, 1.63779),
    (-195.3339, 0.3, None),  # 15
    (36.9284, 3.75, 1.63779),
    (20.9961, 6.8, 1.49702),
    (433.328, 0.5, None),
    (65.9654, 2.654, 1.75504),
    (INF, 0.5, None),  # 20
    (26.0918, 12.912, 1.88306),
    (INF, 19.999, 1.55003),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US10330908B2/objective-1")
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
out["fg1"] = value(build(ROWS[15:21]).paraxial.f2())
out["fg2"] = value(build(ROWS[0:15]).paraxial.f2())
print(json.dumps(out))
