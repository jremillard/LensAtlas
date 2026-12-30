"""Camera lens, 10 elements, 1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.5771, 0.0624, 1.53187),  # 1
    (1.1395, 0.0096, None),
    (0.3863, 0.0889, 1.59424),
    (4.0873, 0.0298, 1.53187),
    (0.2594, 0.182, None),  # 5
    (1.8215, 0.072, 1.56606),
    (-0.1794, 0.024, 1.56028),
    (0.3579, 0.0626, 1.56606),
    (-38.0006, 0.064, None),
    (-0.3624, 0.04, 1.65968),  # 10
    (-5.2876, 0.104, 1.59424),
    (-0.4172, 0.096, None),
    (1.6014, 0.112, 1.59424),
    (-0.8313, 0.4871, None),
    (-0.5332, 0.0464, 1.51859),  # 15
    (-5.7546, 0.032, None),
    (INF, 0.08, 1.51859),
    (INF, 0.000298, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4206972A/table-2")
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
