"""US4059342A/example-2: microscope objective, 10 elements, 1 mm, NA 0.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.7

ROWS = [  # radius, thickness, index
    (5.7173, 0.2375, 1.48749),  # 1
    (1.8929, 0.7126, 1.43389),
    (-1.5637, 0.2375, 1.62041),
    (82.7506, 0.0499, None),
    (3.9309, 0.3563, 1.43389),  # 5
    (21.0727, 3.0879, None),
    (-9.1119, 0.5226, 1.43389),
    (-1.2, 0.1924, 1.6134),
    (-2.8432, 0.0238, None),
    (1.877, 0.3563, 1.43389),  # 10
    (-8.076, 0.0938, None),
    (0.9157, 0.4941, 1.43389),
    (-12.6485, 0.0974, 1.6134),
    (3.4209, 0.0143, None),
    (0.5202, 0.6627, 1.48656),  # 15
    (0.2981, 0.0509, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4059342A/example-2")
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
