"""US4501474A/embodiment-3: microscope objective, 8 elements, 0.878 mm, NA 0.07. Optiland 0.7.1.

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
    (0.2471, 0.0366, 1.497),  # 1
    (-0.3134, 0.0146, 1.54814),
    (-1.2481, 0.0024, None),
    (0.1206, 0.0122, 1.74),
    (0.0746, 0.0605, 1.497),  # 5
    (0.1401, 0.0464, None),
    (-0.1609, 0.0122, 1.713),
    (0.1086, 0.0389, 1.5927),
    (-0.1111, 0.1277, None),
    (-0.0845, 0.0163, 1.52682),  # 10
    (0.1504, 0.1226, None),
    (0.82, 0.0305, 1.641),
    (-0.1601, 0.06392, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4501474A/embodiment-3")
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
