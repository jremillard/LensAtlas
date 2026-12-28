"""US4383739A/table-ii: microscope objective, 5 elements, 2.9 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.64

ROWS = [  # radius, thickness, index
    (8.066, 2.27, 1.518),  # 1
    (-4.0782, 1.65, 1.689),
    (-26.497, 0.82, None),
    (3.1279, 1.75, 1.518),
    (-4.7635, 1.3, 1.699),  # 5
    (-41.075, 0.24, None),
    (1.3694, 1.43, 1.578),
    (3.8123, 0.35838, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4383739A/table-ii")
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
