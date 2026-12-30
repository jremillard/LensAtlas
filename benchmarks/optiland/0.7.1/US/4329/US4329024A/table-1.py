"""Night vision lens, 10 elements, 100 mm, f/1.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (186.991, 6.31, 1.55671),  # 1
    (699.288, 0.311, None),
    (125.84, 16.44, 1.55671),
    (-179.823, 3.553, 1.69895),
    (459.873, 0.311, None),  # 5
    (97.201, 14.043, 1.55671),
    (-299.751, 3.553, 1.52944),
    (106.519, 89.45, None),
    (31.683, 6.155, 1.55671),
    (-69.602, 2.211, 1.69895),  # 10
    (-183.473, 0.76, None),
    (INF, 1.141, None),
    (INF, 1.863, 1.54739),
    (INF, 18.999, 1.69895),
    (INF, 1.261, None),  # 15
    (-83.072, 1.894, 1.69895),
    (47.768, 4.088, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4329024A/table-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
