"""US5708531A/lens-2: microscope objective, 7 elements, 1 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.8

ROWS = [  # radius, thickness, index
    (1.414, 0.26, 1.43388),  # 1
    (-0.993, 0.07, None),
    (-0.89, 0.11, 1.58267),
    (-1.29, 0.13, 1.61266),
    (-2.448, 1.37, None),  # 5
    (0.801, 0.21, 1.49782),
    (-1.323, 0.07, 1.62004),
    (-2.461, 0.1, None),
    (0.438, 0.32, 1.49782),
    (-0.774, 0.16, 1.59507),  # 10
    (0.284, 0.02, None),
    (INF, 0.03, 1.45847),
    (INF, -0.08157, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5708531A/lens-2")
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
