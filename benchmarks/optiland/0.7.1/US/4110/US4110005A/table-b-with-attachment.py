"""Camera lens, 15 elements, 0.27154 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 0.014  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.14, 0.13, 1.805),  # 1
    (1.47, 0.26, None),
    (2.14, 0.13, 1.805),
    (1.47, 0.36, None),
    (6.308, 0.07, 1.805),  # 5
    (1.976, 0.06, None),
    (2.082, 0.26, 1.62),
    (INF, 0.01, None),
    (2.341, 0.15, 1.623),
    (4.961, 0.01, None),  # 10
    (1.805, 0.22, 1.623),
    (12.664, 0.04, None),
    (5.981, 0.05, 1.658),
    (0.567, 0.16, None),
    (-1.086, 0.05, 1.669),  # 15
    (0.652, 0.15, 1.805),
    (7.039, 1.09, None),
    (-0.639, 0.05, 1.624),
    (-1.288, 0.1, None),
    (1.097, 0.1, 1.691),  # 20
    (-3.661, 0.46, None),
    (2.052, 0.1, 1.62),
    (-2.052, 0.01, None),
    (0.686, 0.13, 1.717),
    (26.527, 0.04, None),  # 25
    (-0.848, 0.16, 1.785),
    (0.535, 0.18, None),
    (1.614, 0.19, 1.72),
    (-0.639, 0.7808202, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4110005A/table-b-with-attachment")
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
