"""Reproduction lens, 8 elements, 100 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (25.425, 13.597, 1.61521),  # 1
    (-224.347, 1.7, 1.52365),
    (17.139, 0.986, None),
    (25.514, 2.515, 1.44786),
    (11.693, 4.691, 1.43497),  # 5
    (47.929, 4.936, None),
    (-47.929, 4.691, 1.43497),
    (-11.693, 2.515, 1.44786),
    (-25.514, 0.986, None),
    (-17.139, 1.7, 1.52365),  # 10
    (224.347, 13.597, 1.61521),
    (-25.425, 171.3765, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3941457A/example-2")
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
