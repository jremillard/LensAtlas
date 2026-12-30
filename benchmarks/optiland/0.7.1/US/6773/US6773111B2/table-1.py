"""Projection lens with two prisms, scaled to a focal length of 1, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.8723, 0.5963, 1.804),  # 1
    (9.6811, 0.0394, None),
    (2.3002, 0.1758, 1.72916),
    (1.55, 0.3041, None),
    (2.5032, 0.1311, 1.713),  # 5
    (1.3432, 0.5984, None),
    (-4.131, 0.1102, 1.84666),
    (2.2292, 1.1657, None),
    (-68.8553, 0.4177, 1.51823),
    (-2.0708, 1.7894, None),  # 10
    (4.9811, 0.1013, 1.816),
    (1.3893, 0.2419, 1.84666),
    (-11.8725, 0.1268, None),
    (INF, 0.1506, None),
    (-2.6658, 0.3546, 1.84666),  # 15
    (-0.8822, 0.1013, 1.74),
    (3.4543, 0.0266, None),
    (5.9538, 0.4559, 1.51633),
    (-0.8721, 0.1013, 1.84666),
    (-1.5168, 0.1162, None),  # 20
    (INF, 2.0137, 1.51633),
    (INF, 0.1162, None),
    (27.4024, 0.4334, 1.603),
    (-2.2591, 0.0156, None),
    (3.4275, 0.5825, 1.497),  # 25
    (-1.9512, 0.1102, 1.84666),
    (-10.7451, 0.2546, None),
    (INF, 0.1624, 1.51633),
    (INF, 0.1, None),
    (INF, 1.9362, 1.497),  # 30
    (INF, 0.15, None),
    (INF, 0.07, 1.51633),
    (INF, 0.0, None),  # 33
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6773111B2/table-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
