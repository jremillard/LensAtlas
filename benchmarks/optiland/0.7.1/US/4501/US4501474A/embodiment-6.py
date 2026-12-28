"""US4501474A/embodiment-6: microscope objective, 8 elements, 0.878 mm, NA 0.07. Optiland 0.7.1.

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
    (0.2109, 0.0596, 1.497),  # 1
    (-0.1212, 0.0146, 1.50137),
    (-0.7135, 0.0024, None),
    (0.1166, 0.0122, 1.74),
    (0.07, 0.0499, 1.497),  # 5
    (0.1236, 0.0321, None),
    (-0.1193, 0.0122, 1.713),
    (0.095, 0.0394, 1.5927),
    (-0.1014, 0.1336, None),
    (0.5253, 0.0141, 1.61772),  # 10
    (0.0592, 0.1169, None),
    (-0.4352, 0.033, 1.6223),
    (-0.1044, 0.06394, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4501474A/embodiment-6")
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
