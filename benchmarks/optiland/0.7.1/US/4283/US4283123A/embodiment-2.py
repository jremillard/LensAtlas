"""US4283123A/embodiment-2: microscope objective, 5 elements, 1 mm, NA 0.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.5

ROWS = [  # radius, thickness, index
    (0.7362, 0.1357, 1.6968),  # 1
    (-5.9089, 0.0046, None),
    (0.5082, 0.1485, 1.618),
    (1.6598, 0.0172, None),
    (INF, 0.252, 1.80518),  # 5
    (0.2324, 0.1176, None),
    (-0.4467, 0.3205, 1.617),
    (-0.5175, 0.0143, None),
    (0.4819, 0.0743, 1.6968),
    (-3.5764, 0.4288, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4283123A/embodiment-2")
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
