"""Camera lens, 11 elements, 1 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.29775, 0.06828, 1.51633),  # 1
    (0.61125, 0.21736, None),
    (0.89057, 0.05678, 1.51633),
    (0.43467, 0.28924, None),
    (0.52622, 0.31583, 1.67786),  # 5
    (-0.63863, 0.01869, 1.60562),
    (0.27184, 0.00489, None),
    (0.2828, 0.12722, 1.55115),
    (28.73676, 0.06181, None),
    (4.87763, 0.12794, 1.55361),  # 10
    (-0.29168, 0.00331, None),
    (-0.2828, 0.01869, 1.61293),
    (0.56805, 0.15238, 1.66446),
    (-5.11339, 0.11788, 1.67786),
    (-0.62426, 0.27429, None),  # 15
    (-0.44284, 0.05247, 1.72825),
    (-0.70771, 0.20744, None),
    (-0.53779, 0.06397, 1.58913),
    (-0.90718, 0.3160087, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3634000A/table-1")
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
