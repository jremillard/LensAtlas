"""Camera lens, 8 elements, 80 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-124.833, 2.56, 1.51823),  # 1
    (-84.135, 0.12, None),
    (40.481, 4.0, 1.691),
    (-827.068, 0.12, None),
    (19.079, 4.4, 1.691),  # 5
    (53.204, 0.248, None),
    (68.838, 2.0, 1.74),
    (15.269, 4.0, None),
    (-507.007, 2.0, 1.6968),
    (57.436, 3.2, None),  # 10
    (INF, 3.76, None),
    (-21.951, 2.704, 1.834),
    (-22.564, 23.623, None),
    (-19.415, 2.24, 1.80741),
    (-22.355, 0.12, None),  # 15
    (256.8, 3.2, 1.5817),
    (-46.817, 34.84955, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6512633B2/embodiment-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
