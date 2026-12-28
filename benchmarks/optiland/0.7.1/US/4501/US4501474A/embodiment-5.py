"""US4501474A/embodiment-5: microscope objective, 8 elements, 0.878 mm, NA 0.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.12292

ROWS = [  # radius, thickness, index
    (0.193, 0.0491, 1.497),  # 1
    (-0.1416, 0.0146, 1.50137),
    (-1.3951, 0.0024, None),
    (0.1384, 0.0122, 1.74),
    (0.0777, 0.0476, 1.497),  # 5
    (0.1819, 0.0298, None),
    (-0.1856, 0.0122, 1.6583),
    (0.0816, 0.0579, 1.5927),
    (-0.1468, 0.1087, None),
    (-2.3358, 0.0243, 1.61772),  # 10
    (0.0607, 0.1282, None),
    (-0.6299, 0.033, 1.6223),
    (-0.1126, 0.06335, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4501474A/embodiment-5")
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
