"""US3592530A/table-3: microscope objective, 5 elements, 10.51 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given here
EPD = 8.4077

ROWS = [  # radius, thickness, index
    (-10.938, 1.1, 1.7343),  # 1
    (-18.026, 1.0, None),
    (29.232, 2.0, 1.56606),
    (-29.232, 30.25, None),
    (9.84, 2.0, 1.60973),  # 5
    (-9.84, 1.0, 1.7686),
    (INF, 0.4, None),
    (4.982, 7.0, 1.61022),
    (3.16, 0.794, None),
    (INF, 0.17, 1.52491),  # 10
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US3592530A/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
