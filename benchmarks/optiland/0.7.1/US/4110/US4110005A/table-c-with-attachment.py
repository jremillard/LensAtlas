"""Camera lens, 16 elements, 0.1199 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 0.006  # no value depends on it

ROWS = [  # radius, thickness, index
    (5.64, 0.1, 1.805),  # 1
    (1.35, 0.29, None),
    (5.64, 0.1, 1.805),
    (1.35, 0.21, None),
    (5.279, 0.084, 1.805),  # 5
    (1.67, 0.276, 1.62),
    (INF, 0.004, None),
    (2.339, 0.1, 1.658),
    (4.191, 0.004, None),
    (1.583, 0.221, 1.658),  # 10
    (7.391, 0.029, None),
    (5.201, 0.038, 1.691),
    (0.459, 0.153, None),
    (-0.877, 0.038, 1.669),
    (0.639, 0.113, 1.805),  # 15
    (7.187, 1.198, None),
    (-0.576, 0.042, 1.624),
    (-1.459, 0.016, None),
    (1.055, 0.102, 1.689),
    (-1.682, 0.038, None),  # 20
    (INF, 0.209, 1.517),
    (INF, 0.138, None),
    (1.785, 0.088, 1.62),
    (-1.785, 0.004, None),
    (0.614, 0.109, 1.717),  # 25
    (15.718, 0.031, None),
    (-0.826, 0.251, 1.785),
    (0.468, 0.107, None),
    (0.967, 0.163, 1.72),
    (-0.618, 0.5850217, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4110005A/table-c-with-attachment")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
out["f_a"] = focal_length(build(ROWS[0:4]))
print(json.dumps(out))
