"""US10330908B2/objective-2: microscope objective, 13 elements, 17.983 mm, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 21.5796

ROWS = [  # radius, thickness, index
    (23.2874, 7.796, 1.88306),  # 1
    (52.8145, 5.979, 1.58916),
    (17.8327, 3.365, None),
    (-51.2154, 2.0, 1.43876),
    (13.5162, 6.441, None),  # 5
    (-12.3661, 2.3, 1.73806),
    (-36.2759, 9.425, 1.88306),
    (-21.5308, 0.625, None),
    (30.3231, 3.65, 1.63779),
    (21.1002, 10.971, 1.49702),  # 10
    (-40.9618, 0.3, None),
    (389.9028, 3.4, 1.63779),
    (19.471, 12.352, 1.43876),
    (-19.8226, 3.5, 1.63779),
    (-141.241, 0.3, None),  # 15
    (30.8376, 3.75, 1.65103),
    (16.9651, 7.571, 1.5691),
    (-228.1039, 0.5, None),
    (25.6332, 11.094, 1.88306),
    (INF, 19.999, 1.55003),  # 20
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US10330908B2/objective-2")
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
out["fg1"] = value(build(ROWS[15:19]).paraxial.f2())
out["fg2"] = value(build(ROWS[0:15]).paraxial.f2())
print(json.dumps(out))
