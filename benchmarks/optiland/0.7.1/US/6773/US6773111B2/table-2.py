"""Zoom projection lens with two prisms, scaled to a focal length of 1, table 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d12, d15, d17
    1: (0.4155, 0.8364, 0.2222, 0.1912),
    2: (0.264, 0.7048, 0.414, 0.2825),
}


def rows(d8, d12, d15, d17):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (2.0525, 0.28, 1.72916),  # 1
        (9.4576, 0.0086, None),
        (1.5702, 0.0772, 1.58913),
        (0.9039, 0.3191, None),
        (-26.2322, 0.0656, 1.71736),  # 5
        (0.8764, 0.3092, None),
        (-1.7652, 0.0618, 1.497),
        (3.9824, d8, None),
        (20.7288, 0.217, 1.84666),
        (-2.2248, 0.0084, None),  # 10
        (2.3436, 0.1351, 1.84666),
        (10.9024, d12, None),
        (1.3107, 0.0367, 1.84666),
        (0.7301, 0.2353, 1.61772),
        (-2.3714, d15, None),  # 15
        (1.3065, 0.0367, 1.84666),
        (0.8124, d17, None),
        (-0.8178, 0.0444, 1.84666),
        (1.3456, 0.1463, 1.713),
        (-1.0237, 0.0633, None),  # 20
        (INF, 1.0557, 1.51633),
        (INF, 0.0633, None),
        (4.0684, 0.1959, 1.801),
        (-2.6913, 0.0084, None),
        (2.4213, 0.1605, 1.84666),  # 25
        (10.1662, 0.1301, None),
        (INF, 0.045, 1.51633),
        (INF, 0.015, None),
        (INF, 0.045, 1.51633),
        (INF, 0.05, None),  # 30
        (INF, 1.0557, 1.497),
        (INF, 0.08, None),
        (INF, 0.0367, 1.51633),
        (INF, 0.0, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6773111B2/table-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
print(json.dumps(out))
